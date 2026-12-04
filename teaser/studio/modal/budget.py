"""Cost guard for GPU benchmark runs. Pure Python: runs without Modal, so a plan can be priced first.

    python3 -I teaser/studio/modal/budget.py teaser/studio/bench/cases.round1.json            # whole file
    python3 -I teaser/studio/modal/budget.py teaser/studio/bench/cases.round1.json --only k-eye-macro-a,v-eye-ltx
    python3 -I teaser/studio/modal/budget.py ... --gpu H100 --budget-usd 6

The expected seconds per app are planning numbers, not measurements of our cases: Freefield's own
lab timings on an L40S where they exist (video 64-71 s, camera-moves 364 s, upscale-video 563 s,
create-image 38-51 s), padded, and a scaled guess for the Wan 2.2 apps we added. Calibrated on 4 Dec
with the smoke test and batch 1 (results/ci-*/results.jsonl).

Rates are list prices checked on 4 Dec 2026 (Modal per second; verify at modal.com/pricing before
a run). Modal also bills the container's CPU and memory next to the GPU: CPU_MEM_FACTOR covers it.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

# Modal list prices, read from modal.com/pricing on 4 Dec 2026 (per second; verify before a run)
GPU_USD_PER_S = {"L40S": 0.000553, "A100-80GB": 0.000747, "H100": 0.001192}
GPU_USD_PER_H = {k: v * 3600 for k, v in GPU_USD_PER_S.items()}
CPU_USD_PER_CORE_S = 0.0000131      # physical core
MEM_USD_PER_GIB_S = 0.00000222
VOLUME_USD_PER_GIB_MONTH = 0.09     # after 1 TiB a month free: our ~130 GB of weights cost nothing
EGRESS_USD_PER_GIB = 0.04           # after the plan's included egress; results are a few hundred MB
# what our containers request (ayodhya_lab.py uses these numbers, so the estimate matches the bill)
GPU_CPU_CORES, GPU_MEM_GIB = 4, 32
FETCH_CPU_CORES, FETCH_MEM_GIB = 4, 8
MARGIN = 1.10                       # billing above the request, image build, rounding
CPU_MEM_FACTOR = 1 + (GPU_CPU_CORES * CPU_USD_PER_CORE_S + GPU_MEM_GIB * MEM_USD_PER_GIB_S) / GPU_USD_PER_S["L40S"]
CPU_FETCH_USD_PER_H = (FETCH_CPU_CORES * CPU_USD_PER_CORE_S + FETCH_MEM_GIB * MEM_USD_PER_GIB_S) * 3600
FETCH_GB_PER_S = 0.15               # conservative download speed from Hugging Face into the volume
COLD_START_S = 150           # container start, ComfyUI start, first import
MODEL_SWITCH_S = 60          # loading a different model set from the volume
SAFETY = 1.25                # every case estimate is padded by this

# planning seconds per case on an L40S, at the app's default size
APP_S = {
    "z-image": 15, "qwen-edit": 30, "create-image": 60, "cinema-studio": 60, "character": 75, "edit-image": 60,
    "video": 90, "transitions": 110,
    "camera-moves": 400, "upscale-video": 600,
    # measured 4 Dec on Modal L40S: Wan 2.2 4-step 480x832 81 frames = 59 s (smoke test); scaled by pixels x1.5
    "wan22-i2v": 200,    # 4-step LoRA, 720x1280, 81 frames; full 20+20 steps is ~5x
    "wan22-flf": 1000,   # 20 steps split 10/10 with CFG (two passes a step), 720x1280, 81 frames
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
    """GPU + the container's CPU and memory, with the margin."""
    per_s = GPU_USD_PER_S[gpu] + GPU_CPU_CORES * CPU_USD_PER_CORE_S + GPU_MEM_GIB * MEM_USD_PER_GIB_S
    return seconds * per_s * MARGIN


def fetch_usd(gb: float) -> float:
    """The CPU container that downloads weights (only files not yet in the volume)."""
    return (gb / FETCH_GB_PER_S + 120) * CPU_FETCH_USD_PER_H / 3600 * MARGIN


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
    return int(budget_usd / usd(1, gpu))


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
