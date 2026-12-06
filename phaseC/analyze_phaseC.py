#!/usr/bin/env python3
"""Analyse indépendante phase C UNIVERSAL_LOG v8.11.3 depuis les artefacts GitHub.

Recalcule depuis les checkpoints (pas depuis les rapports embarqués, qui servent
de confrontation) : rejets alpha 0,01/0,03/0,05 + IC Wilson 95 %, pilotes,
taux d'échec, rétention IAAFT, taux ajusté par agent, complétude des trial_id,
hachages SHA-256 des zips. Sortie JSON + résumé texte.
"""
import zipfile, json, glob, os, sys, hashlib, collections, statistics, math, re

Z = 1.959963984540054  # quantile normal 97,5 %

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

# nom d'artefact -> (bras, variante, système, n_points attendu, n_graines attendu)
EXPECTED = {}
for v in ("katz27", "agents28"):
    for s in ("white_noise", "ar1_085", "ar2_osc", "arma11"):
        EXPECTED[f"phaseC-{v}-{s}"] = ("phaseC", v, s, 300, 1000)
    for s in ("white_noise", "ar1_085"):
        for n in (100, 800):
            EXPECTED[f"size-{v}-{s}-n{n}"] = ("size", v, s, n, 50)
    for s in ("lorenz63", "henon", "garch11"):
        EXPECTED[f"power-{v}-{s}"] = ("power", v, s, 300, 50)

def artifact_name(path):
    base = os.path.basename(path)
    m = re.search(r"(phaseC|size|power)-(katz27|agents28)-[a-z0-9_]+(?:-n\d+)?(?=\.zip$)", base)
    return m.group(0) if m else None

def analyze_zip(path):
    name = artifact_name(path)
    arm, variant, system, n_points_exp, n_seeds_exp = EXPECTED[name]
    z = zipfile.ZipFile(path)
    names = z.namelist()
    nonck = [n for n in names if not n.startswith("checkpoints/")]
    report_name = [n for n in names if re.match(r"report_.*\.json$", n)]
    report = json.loads(z.read(report_name[0])) if report_name else None
    trials = []
    for n in names:
        if n.startswith("checkpoints/") and n.endswith(".json"):
            trials.append(json.loads(z.read(n)))
    trials.sort(key=lambda d: d["trial_id"])
    ids = [d["trial_id"] for d in trials]
    ok = [d for d in trials if d.get("status") == "ok"]
    failed = [d for d in trials if d.get("status") != "ok"]
    out = {
        "artifact": name, "zip_file": os.path.basename(path),
        "zip_size_bytes": os.path.getsize(path), "zip_sha256": sha256_file(path),
        "arm": arm, "variant": variant, "system": system,
        "n_points_expected": n_points_exp, "n_seeds_expected": n_seeds_exp,
        "zip_entries": len(names), "non_checkpoint_entries": nonck,
        "n_checkpoints": len(trials),
        "trial_ids_complete_0_to_Nminus1": ids == list(range(n_seeds_exp)),
        "trial_id_min": min(ids) if ids else None, "trial_id_max": max(ids) if ids else None,
        "systems_in_checkpoints": sorted({d.get("system") for d in trials}),
        "n_points_in_checkpoints": sorted({d.get("n_points") for d in trials}),
        "n_surrogates_requested": sorted({d.get("n_surrogates_requested") for d in trials}),
        "hypothesis_roles": sorted({str(d.get("hypothesis_role")) for d in trials}),
        "agents_tested_values": sorted({d.get("agents_tested") for d in trials}),
        "n_ok": len(ok), "n_failed": len(failed),
        "failure_rate": len(failed) / len(trials) if trials else None,
        "failed_trials": [{"trial_id": d["trial_id"], "status": d.get("status"),
                           "error": str(d.get("error"))[:300]} for d in failed],
        "retention_median": statistics.median([d["surrogate_retention_ratio"] for d in ok]) if ok else None,
        "retention_min": min([d["surrogate_retention_ratio"] for d in ok]) if ok else None,
        "n_surrogates_common_min": min([d["n_surrogates_common"] for d in ok]) if ok else None,
        "n_surrogates_common_median": statistics.median([d["n_surrogates_common"] for d in ok]) if ok else None,
        "alpha_admissible_counts": {a: sum(1 for d in ok if d.get("alpha_admissibility", {}).get(a))
                                    for a in ("0.01", "0.03", "0.05")},
        "rejections": {},
        "report_embedded": None,
        "report_confrontation": {},
    }
    for a in (0.01, 0.03, 0.05):
        rej = [d for d in ok if d["p_maxT_global"] <= a]
        drivers = collections.Counter(d["driver_agent"] for d in rej)
        out["rejections"][str(a)] = {
            "n_rejected": len(rej), "n_valid": len(ok),
            "rate": len(rej) / len(ok) if ok else None,
            "wilson95": wilson(len(rej), len(ok)),
            "rejected_trial_ids": [d["trial_id"] for d in rej],
            "drivers": dict(drivers.most_common()),
        }
    # taux ajusté par agent (p_maxT_by_agent <= alpha), alpha principal et 0,05
    agents = sorted({ag for d in ok for ag in d.get("p_maxT_by_agent", {})})
    out["agents_in_p_maxT_by_agent"] = agents
    out["per_agent_adjusted_rejections"] = {}
    for a in (0.03, 0.05):
        counts = {ag: sum(1 for d in ok if d.get("p_maxT_by_agent", {}).get(ag, 1.0) <= a)
                  for ag in agents}
        out["per_agent_adjusted_rejections"][str(a)] = dict(
            sorted(counts.items(), key=lambda kv: -kv[1]))
    # graines pour confrontation inter-variantes
    out["_trial_seeds"] = {d["trial_id"]: [d.get("trial_seed"), d.get("iaaft_seed")] for d in trials}
    out["_p_global"] = {d["trial_id"]: d.get("p_maxT_global") for d in trials}
    out["_drivers_all"] = {d["trial_id"]: d.get("driver_agent") for d in trials}
    if report is not None:
        keep = {k: report.get(k) for k in (
            "campaign", "variant", "systems", "n_seeds", "n_surrogates", "n_points",
            "master_seed", "profile", "monolith_sha256", "driver_sha256", "code_sha256",
            "env_fingerprint", "n_resumed_from_checkpoint", "n_retried_from_checkpoint",
            "elapsed_seconds", "export_status", "export_format")}
        out["report_embedded"] = keep
        summ = report.get("summary", {}).get(system, {})
        for a in ("0.01", "0.03", "0.05"):
            if a in summ:
                mine = out["rejections"][a]
                out["report_confrontation"][a] = {
                    "report_n_rejected": summ[a].get("n_rejected"),
                    "mine_n_rejected": mine["n_rejected"],
                    "report_n_valid": summ[a].get("n_seeds_valid"),
                    "report_n_failed": summ[a].get("n_seeds_failed"),
                    "report_wilson95": [summ[a].get("wilson_95_lower"), summ[a].get("wilson_95_upper")],
                    "mine_wilson95": mine["wilson95"],
                    "wilson_max_abs_diff": max(
                        abs(summ[a]["wilson_95_lower"] - mine["wilson95"][0]),
                        abs(summ[a]["wilson_95_upper"] - mine["wilson95"][1])),
                }
    return out

def main():
    dl_dir = sys.argv[1]
    out_path = sys.argv[2]
    zips = sorted(glob.glob(os.path.join(dl_dir, "*.zip")))
    results = {}
    for zp in zips:
        name = artifact_name(zp)
        if name is None or name not in EXPECTED:
            print("IGNORÉ (nom non reconnu):", zp); continue
        if name in results:
            print("DOUBLON:", name, zp); continue
        r = analyze_zip(zp)
        results[name] = r
        rej = {a: r["rejections"][a]["n_rejected"] for a in ("0.01", "0.03", "0.05")}
        print(f"{name}: ck={r['n_checkpoints']} ok={r['n_ok']} échecs={r['n_failed']} "
              f"rejets={rej} rétention_méd={r['retention_median']} "
              f"ids_complets={r['trial_ids_complete_0_to_Nminus1']}")
    missing = sorted(set(EXPECTED) - set(results))
    print("Manquants:", missing)
    # confrontation inter-variantes : graines identiques ? p identiques ?
    cross = {}
    for name, r in results.items():
        if r["variant"] != "katz27":
            continue
        other = name.replace("katz27", "agents28")
        if other not in results:
            continue
        o = results[other]
        seed_same = sum(1 for i in r["_trial_seeds"]
                        if r["_trial_seeds"][i] == o["_trial_seeds"].get(i))
        p_same = sum(1 for i in r["_p_global"] if r["_p_global"][i] == o["_p_global"].get(i))
        cross[name] = {"vs": other, "n_trials": len(r["_trial_seeds"]),
                       "trial_and_iaaft_seeds_identical": seed_same,
                       "p_maxT_global_identical": p_same}
        print("XVAR", name, cross[name])
    for r in results.values():
        for k in ("_trial_seeds", "_p_global", "_drivers_all"):
            r.pop(k, None)
    doc = {"source_dir": dl_dir, "n_artifacts_expected": len(EXPECTED),
           "n_artifacts_analyzed": len(results), "missing": missing,
           "cross_variant": cross, "artifacts": results}
    with open(out_path, "w") as f:
        json.dump(doc, f, indent=1, ensure_ascii=False)
    print("Écrit:", out_path)

if __name__ == "__main__":
    main()
