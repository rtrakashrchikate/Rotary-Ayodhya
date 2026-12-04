"""Cost guard for GPU benchmark runs. Pure Python: runs without Modal, so a plan can be priced first.

    python3 -I teaser/studio/modal/budget.py teaser/studio/bench/cases.round1.json            # whole file
    python3 -I teaser/studio/modal/budget.py teaser/studio/bench/cases.round1.json --only k-eye-macro-a,v-eye-ltx
    python3 -I teaser/studio/modal/budget.py ... --gpu H100 --budget-usd 6

The expected seconds per app are planning numbers, not measurements of our cases: Freefield's own
lab timings on an L40S where they exist (video 64-71 s, camera-moves 364 s, upscale-video 563 s,
create-image 38-51 s), padded, and a scaled guess for the Wan 2.2 apps we added. Round 1 replaces
them with the measured times in results.jsonl.

Rates are list prices checked on 4 Dec 2026 (Modal per second; verify at modal.com/pricing before
a run). Modal also bills the container's CPU and memory next to the GPU: CPU_MEM_FACTOR covers it.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

# USD per GPU hour, Modal list price (per-second billing)
GPU_USD_PER_H = {"L40S": 1.95, "A100-80GB": 2.50, "H100": 3.95}
CPU_MEM_FACTOR = 1.10        # CPU cores and memory billed beside the GPU
CPU_FETCH_USD_PER_H = 0.25   # the CPU-only model download container (4 cores, 8 GiB), generous
COLD_START_S = 150           # container start, ComfyUI start, first import
MODEL_SWITCH_S = 60          # loading a different model set from the volume
SAFETY = 1.25                # every case estimate is padded by this

# planning seconds per case on an L40S, at the app's default size
APP_S = {
    "z-image": 15, "create-image": 60, "cinema-studio": 60, "character": 75, "edit-image": 60,
    "video": 90, "transitions": 110,
    "camera-moves": 400, "upscale-video": 600,
    "wan22-i2v": 360,    # 4-step LoRA, 720x1280, 81 frames; full 20+20 steps is ~5x
    "wan22-flf": 900,    # 20 steps split 10/10, 720x1280, 81 frames
}
DEFAULT_S = 300
GPU_SPEED = {"L40S": 1.0, "A100-80GB": 1.15, "H100": 1.9}   # rough throughput relative to an L40S


def case_seconds(case: dict, gpu: str = "L40S") -> float:
    app, v = case["app"], case.get("values", {})
    s = APP_S.get(app, DEFAULT_S)
    if app.startswith("wan22"):
        s *= (int(v.get("width", 720)) * int(v.get("height", 1280))) / (720 * 1280)
        s *= int(v.get("frames", 81)) / 81
        if app == "wan22-i2v" and not v.get("enable_4steps_lora", False):
            s *= 5
    return s * SAFETY / GPU_SPEED.get(gpu, 1.0)


def usd(seconds: float, gpu: str) -> float:
    return seconds / 3600 * GPU_USD_PER_H[gpu] * CPU_MEM_FACTOR


def plan(cases: list[dict], gpu: str = "L40S") -> dict:
    rows, total_s, prev = [], COLD_START_S, None
    for c in cases:
        s = case_seconds(c, gpu)
        if c["app"] != prev:
            s += MODEL_SWITCH_S
            prev = c["app"]
        total_s += s
        rows.append({"id": c["id"], "app": c["app"], "seconds": round(s), "usd": round(usd(s, gpu), 3)})
    return {"gpu": gpu, "cases": len(cases), "gpu_seconds": round(total_s),
            "usd": round(usd(total_s, gpu), 2), "rows": rows}


def hard_timeout_s(budget_usd: float, gpu: str) -> int:
    """The longest a GPU container may live on this budget: Modal kills it at this point."""
    return int(budget_usd / (GPU_USD_PER_H[gpu] * CPU_MEM_FACTOR) * 3600)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("cases", type=Path)
    ap.add_argument("--only", default="")
    ap.add_argument("--gpu", default="L40S", choices=sorted(GPU_USD_PER_H))
    ap.add_argument("--budget-usd", type=float, default=6.0)
    a = ap.parse_args(argv)
    cases = json.loads(a.cases.read_text(encoding="utf-8"))["cases"]
    if a.only:
        keep = set(a.only.split(","))
        cases = [c for c in cases if c["id"] in keep]
    p = plan(cases, a.gpu)
    for r in p["rows"]:
        print(f"  {r['id']:<26} {r['app']:<15} {r['seconds']:>6}s  ${r['usd']:.3f}")
    print(f"{p['cases']} cases on {a.gpu}: ~{p['gpu_seconds'] / 60:.0f} GPU min, ~${p['usd']:.2f} "
          f"(budget ${a.budget_usd:.2f}, hard stop after {hard_timeout_s(a.budget_usd, a.gpu) / 60:.0f} min)")
    return 0 if p["usd"] <= a.budget_usd else 2


if __name__ == "__main__":
    sys.exit(main())
