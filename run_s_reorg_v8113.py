#!/usr/bin/env python3
"""Campagne confirmatoire S_reorg, UNIVERSAL_LOG v8.11.3 gelée.

Protocole : PROTOCOLE_S_REORG_v8.11.3.md (gelé le 6 déc. 2026).
5 bancs, 200 graines par banc, graine maîtresse 20261207, n=300,
199 substituts IAAFT, fenêtre 60, 10 fenêtres par côté, support commun
primaire. Checkpoints par essai, reprise sans écrasement.
"""
import argparse
import hashlib
import importlib.util
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

HERE = Path(__file__).resolve().parent
MONOLITH = HERE / "UNIVERSAL_LOG_v8.11.3_agents_monolith.py"
EXPECTED_SHA256 = "67cf9b4d17271b11cda32de00a67a9b975657a82f1ea22faf17b2197c77cacda"
BENCHES = (
    "H0_stationary_ar1",
    "H1_marginal_shift",
    "H2_dynamic_reorg_same_marginal",
    "H2a_exact_same_values_permuted",
    "H2b_same_marginal_iaaft",
)


def load_monolith():
    actual = hashlib.sha256(MONOLITH.read_bytes()).hexdigest()
    if actual != EXPECTED_SHA256:
        raise SystemExit(f"SHA-256 monolithe mismatch: {actual} != {EXPECTED_SHA256}")
    spec = importlib.util.spec_from_file_location("ulog_v8113_frozen", MONOLITH)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["ulog_v8113_frozen"] = mod
    spec.loader.exec_module(mod)
    return mod


def provenance(task):
    raw = (
        f"s_reorg|{EXPECTED_SHA256}|{task['bench']}|{task['trial_id']}|"
        f"{task['seed']}|{task['n_points']}|{task['n_surrogates']}|"
        f"window{task['window_len']}|win{task['n_windows_per_side']}"
    )
    return hashlib.sha256(raw.encode()).hexdigest()


def worker(task):
    for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
        os.environ[k] = "1"
    mod = sys.modules.get("ulog_v8113_frozen") or load_monolith()
    t0 = time.perf_counter()
    bm = mod.generate_reorg_benchmark_signals(n=task["n_points"], seed=task["seed"])
    sig, mid, desc = bm[task["bench"]]
    res = mod.test_collective_reorganization_s_reorg(
        sig,
        mid,
        n_surrogates=task["n_surrogates"],
        alpha=0.03,
        n_windows_per_side=task["n_windows_per_side"],
        window_len=task["window_len"],
        seed=task["seed"] + 1000,
        tau_strategy="fixed",
        surrogate_mode="iaaft",
    )
    rj = {}
    df_p = res.get("reorganization_pairs_df")
    if df_p is not None:
        ok_p = df_p[df_p["status"] == "ok"]
        for ag in sorted(set(ok_p["agent_a"]).union(set(ok_p["agent_b"]))):
            sub = ok_p[(ok_p["agent_a"] == ag) | (ok_p["agent_b"] == ag)]
            if len(sub) > 0:
                vals = sub["delta_rho_post_minus_pre"].to_numpy(dtype=float)
                rj[ag] = float((vals ** 2).mean())
    return {
        "bench": task["bench"],
        "desc": desc,
        "trial_id": task["trial_id"],
        "seed": task["seed"],
        "n_points": task["n_points"],
        "n_surrogates": task["n_surrogates"],
        "window_len": task["window_len"],
        "n_windows_per_side": task["n_windows_per_side"],
        "status": res.get("status"),
        "S_reorg_adaptive_support": res.get("S_reorg_adaptive_support"),
        "p_value_adaptive": res.get("p_value_adaptive"),
        "S_reorg_common_support": res.get("S_reorg_common_support"),
        "p_value_common": res.get("p_value_common"),
        "n_pairs_observed": res.get("n_pairs_observed"),
        "n_pairs_common": res.get("n_pairs_common"),
        "R_j": rj,
        "top_Rj_agent": max(rj.items(), key=lambda kv: kv[1])[0] if rj else None,
        "elapsed_seconds": round(time.perf_counter() - t0, 3),
        "provenance_hash": provenance(task),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bench", choices=BENCHES, required=True)
    ap.add_argument("--n-seeds", type=int, default=200)
    ap.add_argument("--n-surrogates", type=int, default=199)
    ap.add_argument("--n-points", type=int, default=300)
    ap.add_argument("--master-seed", type=int, default=20261207)
    ap.add_argument("--window-len", type=int, default=60)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    load_monolith()
    out = Path(args.out)
    ckpt = out / "checkpoints"
    ckpt.mkdir(parents=True, exist_ok=True)
    tasks = []
    done = []
    for i in range(args.n_seeds):
        task = {
            "bench": args.bench,
            "trial_id": i,
            "seed": args.master_seed + i,
            "n_points": args.n_points,
            "n_surrogates": args.n_surrogates,
            "window_len": args.window_len,
            "n_windows_per_side": 10,
        }
        f = ckpt / f"{args.bench}__trial_{i:05d}.json"
        if f.exists():
            saved = json.loads(f.read_text(encoding="utf-8"))
            if saved.get("provenance_hash") == provenance(task):
                done.append(saved)
                continue
        tasks.append(task)

    t0 = time.time()
    results = list(done)
    if tasks:
        with ProcessPoolExecutor(max_workers=args.workers) as pool:
            futs = {pool.submit(worker, t): t for t in tasks}
            for fut in as_completed(futs):
                rec = fut.result()
                f = ckpt / f"{args.bench}__trial_{rec['trial_id']:05d}.json"
                f.write_text(json.dumps(rec, indent=2), encoding="utf-8")
                results.append(rec)
    results.sort(key=lambda r: r["trial_id"])

    def rejections(key, alpha):
        return int(sum(1 for r in results if r.get(key) is not None and r[key] <= alpha))

    report = {
        "campaign": "s_reorg_confirm_v8.11.3",
        "bench": args.bench,
        "n_seeds": args.n_seeds,
        "n_surrogates": args.n_surrogates,
        "n_points": args.n_points,
        "master_seed": args.master_seed,
        "window_len": args.window_len,
        "n_windows_per_side": 10,
        "primary_statistic": "p_value_common",
        "monolith_sha256": EXPECTED_SHA256,
        "driver_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "n_resumed_from_checkpoint": len(done),
        "elapsed_seconds": round(time.time() - t0, 2),
        "n_failed": int(sum(1 for r in results if r.get("status") not in ("ok", "insufficient_null_resolution"))),
        "n_insufficient_null_resolution": int(sum(1 for r in results if r.get("status") == "insufficient_null_resolution")),
        "rejections_common": {str(a): rejections("p_value_common", a) for a in (0.03, 0.05)},
        "rejections_adaptive": {str(a): rejections("p_value_adaptive", a) for a in (0.03, 0.05)},
        "trials": [
            {k: r.get(k) for k in (
                "trial_id", "seed", "status", "S_reorg_common_support", "p_value_common",
                "S_reorg_adaptive_support", "p_value_adaptive", "n_pairs_common",
                "top_Rj_agent", "provenance_hash")}
            for r in results
        ],
    }
    (out / f"report_s_reorg_{args.bench}.json").write_text(
        json.dumps(report, indent=2), encoding="utf-8"
    )
    print(json.dumps({k: v for k, v in report.items() if k != "trials"}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
