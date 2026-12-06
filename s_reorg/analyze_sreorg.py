#!/usr/bin/env python3
"""Analyse indépendante campagne S_reorg UNIVERSAL_LOG v8.11.3.

Recalcule depuis les checkpoints des 5 artefacts GitHub du run 47675355076
(pas depuis les rapports embarqués, qui servent de confrontation) :
rejets support commun/adaptatif alpha 0,03/0,05 + IC Wilson 95 %,
S_reorg médiane/plage/quartiles, R_j agrégé par agent, top agents,
complétude trial_id/graines, échecs, hachages SHA-256 des zips.
"""
import zipfile, json, os, hashlib, collections, statistics, math, pathlib

Z = 1.959963984540054

def wilson(k, n):
    if n == 0:
        return [None, None]
    p = k / n
    d = 1 + Z * Z / n
    c = (p + Z * Z / (2 * n)) / d
    h = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / d
    return [max(0.0, c - h), min(1.0, c + h)]

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def quantiles(vals):
    s = sorted(vals)
    def q(p):
        if not s:
            return None
        i = (len(s) - 1) * p
        lo, hi = math.floor(i), math.ceil(i)
        return s[lo] if lo == hi else s[lo] * (hi - i) + s[hi] * (i - lo)
    return {"median": statistics.median(s) if s else None,
            "q1": q(0.25), "q3": q(0.75),
            "min": s[0] if s else None, "max": s[-1] if s else None,
            "mean": statistics.fmean(s) if s else None}

BASE = pathlib.Path.home() / "workspace/goals/universal-log-v8-11-3-phase-b-calibration/hidden_files/git_sreorg"
BENCHES = ["H0_stationary_ar1", "H1_marginal_shift",
           "H2_dynamic_reorg_same_marginal", "H2a_exact_same_values_permuted",
           "H2b_same_marginal_iaaft"]

results = {}
for bench in BENCHES:
    zpath = BASE / f"s-reorg-{bench}.zip"
    z = zipfile.ZipFile(zpath)
    names = z.namelist()
    trials = [json.loads(z.read(n)) for n in names
              if n.startswith("checkpoints/") and n.endswith(".json")]
    trials.sort(key=lambda d: d["trial_id"])
    report_name = [n for n in names if n.startswith("report_")][0]
    report = json.loads(z.read(report_name))
    ok = [d for d in trials if d.get("status") == "ok"]
    failed = [d for d in trials if d.get("status") != "ok"]
    out = {
        "bench": bench,
        "desc_values": sorted({str(d.get("desc")) for d in trials}),
        "zip_file": zpath.name, "zip_size_bytes": zpath.stat().st_size,
        "zip_sha256": sha256_file(zpath),
        "zip_entries": len(names),
        "non_checkpoint_entries": [n for n in names if not n.startswith("checkpoints/")],
        "n_checkpoints": len(trials),
        "trial_ids_complete_0_199": [d["trial_id"] for d in trials] == list(range(200)),
        "seeds_master_plus_i": all(d["seed"] == 20261207 + d["trial_id"] for d in trials),
        "seed_min": min(d["seed"] for d in trials), "seed_max": max(d["seed"] for d in trials),
        "n_points_values": sorted({d["n_points"] for d in trials}),
        "n_surrogates_values": sorted({d["n_surrogates"] for d in trials}),
        "window_len_values": sorted({d["window_len"] for d in trials}),
        "n_windows_per_side_values": sorted({d["n_windows_per_side"] for d in trials}),
        "status_counts": dict(collections.Counter(d.get("status") for d in trials)),
        "n_ok": len(ok), "n_failed": len(failed),
        "failure_rate": len(failed) / len(trials) if trials else None,
        "provenance_hashes_unique": len({d.get("provenance_hash") for d in trials}),
        "elapsed_seconds_sum_trials": sum(d.get("elapsed_seconds", 0) for d in trials),
        "rejections": {}, "S_reorg": {}, "p_values": {},
        "n_pairs": {},
        "top_Rj_agent_counts": dict(collections.Counter(
            d["top_Rj_agent"] for d in ok).most_common()),
        "report_embedded": {k: report.get(k) for k in (
            "campaign", "bench", "n_seeds", "n_surrogates", "n_points",
            "master_seed", "window_len", "n_windows_per_side",
            "primary_statistic", "monolith_sha256", "driver_sha256",
            "n_resumed_from_checkpoint", "elapsed_seconds", "n_failed",
            "n_insufficient_null_resolution", "rejections_common",
            "rejections_adaptive")},
    }
    for support, pkey, skey in (("common", "p_value_common", "S_reorg_common_support"),
                                ("adaptive", "p_value_adaptive", "S_reorg_adaptive_support")):
        out["rejections"][support] = {}
        for a in (0.03, 0.05):
            rej = [d for d in ok if d[pkey] <= a]
            out["rejections"][support][str(a)] = {
                "n_rejected": len(rej), "n_valid": len(ok),
                "rate": len(rej) / len(ok) if ok else None,
                "wilson95": wilson(len(rej), len(ok)),
                "rejected_trial_ids": [d["trial_id"] for d in rej],
                "rejected_p_values": sorted(d[pkey] for d in rej),
            }
        out["S_reorg"][support] = quantiles([d[skey] for d in ok])
        out["p_values"][support] = quantiles([d[pkey] for d in ok])
    for key in ("n_pairs_observed", "n_pairs_common"):
        vals = [d[key] for d in ok if key in d]
        out["n_pairs"][key] = {"values_counts": dict(collections.Counter(vals)),
                               **quantiles(vals)} if vals else None
    # R_j agrégé
    agents = sorted({ag for d in ok for ag in d.get("R_j", {})})
    rj = {}
    for ag in agents:
        vals = [d["R_j"][ag] for d in ok if ag in d.get("R_j", {})]
        rej_vals = [d["R_j"][ag] for d in ok
                    if d["p_value_common"] <= 0.03 and ag in d.get("R_j", {})]
        rj[ag] = {"n": len(vals), **quantiles(vals),
                  "mean_rejected_common_003": statistics.fmean(rej_vals) if rej_vals else None,
                  "n_top": out["top_Rj_agent_counts"].get(ag, 0)}
    out["R_j_agents"] = agents
    out["R_j_aggregated"] = dict(sorted(rj.items(), key=lambda kv: -kv[1]["mean"]))
    # confrontation rapport embarqué
    rt = {d["trial_id"]: d for d in report.get("trials", [])}
    mism = []
    for d in trials:
        r = rt.get(d["trial_id"])
        if r is None:
            mism.append({"trial_id": d["trial_id"], "issue": "absent du rapport"})
            continue
        for k in ("seed", "status", "S_reorg_common_support", "p_value_common",
                  "S_reorg_adaptive_support", "p_value_adaptive",
                  "n_pairs_common", "top_Rj_agent", "provenance_hash"):
            if r.get(k) != d.get(k):
                mism.append({"trial_id": d["trial_id"], "field": k,
                             "checkpoint": d.get(k), "report": r.get(k)})
    out["report_confrontation"] = {
        "n_report_trials": len(rt), "n_mismatches": len(mism),
        "mismatches_sample": mism[:10],
        "rejections_common_match": all(
            report["rejections_common"][str(a)] == out["rejections"]["common"][str(a)]["n_rejected"]
            for a in (0.03, 0.05)),
        "rejections_adaptive_match": all(
            report["rejections_adaptive"][str(a)] == out["rejections"]["adaptive"][str(a)]["n_rejected"]
            for a in (0.03, 0.05)),
    }
    results[bench] = out

criteria = {
    "H0_common_003_le_6": results["H0_stationary_ar1"]["rejections"]["common"]["0.03"]["n_rejected"] <= 6,
    "H1_common_003_le_6": results["H1_marginal_shift"]["rejections"]["common"]["0.03"]["n_rejected"] <= 6,
    "H2b_common_003_ge_100": results["H2b_same_marginal_iaaft"]["rejections"]["common"]["0.03"]["n_rejected"] >= 100,
    "failure_rate_lt_2pct_each": all(results[b]["failure_rate"] < 0.02 for b in BENCHES),
}
doc = {"run_id": 47675355076, "repo": "FindPrint/universal-log-v8113-calibration",
       "protocol": "PROTOCOLE_S_REORG_v8.11.3.md", "benches": results,
       "criteria": criteria}
outpath = BASE.parent / "analyse_sreorg.json"
outpath.write_text(json.dumps(doc, indent=2, ensure_ascii=False))
print("écrit", outpath)
for b in BENCHES:
    r = results[b]
    print(b, r["desc_values"], "ok", r["n_ok"], "failed", r["n_failed"],
          "common .03/.05", r["rejections"]["common"]["0.03"]["n_rejected"],
          r["rejections"]["common"]["0.05"]["n_rejected"],
          "adaptive .03/.05", r["rejections"]["adaptive"]["0.03"]["n_rejected"],
          r["rejections"]["adaptive"]["0.05"]["n_rejected"],
          "Smed common", round(r["S_reorg"]["common"]["median"], 4),
          "range", round(r["S_reorg"]["common"]["min"], 4), round(r["S_reorg"]["common"]["max"], 4),
          "mismatch", r["report_confrontation"]["n_mismatches"],
          "top", list(r["top_Rj_agent_counts"].items())[:3])
print("critères", criteria)
