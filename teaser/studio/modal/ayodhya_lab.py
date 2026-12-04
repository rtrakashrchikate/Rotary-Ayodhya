"""Ayodhya benchmark runner on Modal: Freefield's ComfyUI image, our apps, strict spending limits.

Nothing here runs until someone with a Modal account runs it; see teaser/studio/modal/README.md.

    python3 -I teaser/studio/modal/budget.py teaser/studio/bench/cases.round1.json        # price it first (free)
    modal run teaser/studio/modal/ayodhya_lab.py --cases teaser/studio/bench/cases.round1.json --budget-usd 6.6
    modal run teaser/studio/modal/ayodhya_lab.py --only k-eye-macro-a,v-eye-ltx --budget-usd 1
    modal run teaser/studio/modal/ayodhya_lab.py::fetch_only --cases ...     # download weights only (CPU)
    modal run teaser/studio/modal/ayodhya_lab.py::storage                    # what the volumes hold
    modal run teaser/studio/modal/ayodhya_lab.py::prune --path /diffusion_models/<file>   # free space
    modal run teaser/studio/modal/ayodhya_lab.py::pull --run-id <id>         # copy back a run

Spending controls, in the order they act:
 1. The plan is priced locally (budget.py) and the run refuses to start if it exceeds --budget-usd.
 2. Model weights are downloaded on a CPU-only container first, so no GPU is billed while they arrive.
    The GPU container never downloads: a case whose weights are missing is skipped.
 3. Before each case the GPU container compares the money spent so far plus that case's estimate
    with the budget, and stops cleanly if it would go over.
 4. A watchdog thread ends the container (os._exit) the moment the spend reaches the budget,
    even in the middle of a case.
 5. Modal's own function timeout is set from the budget (AYODHYA_BUDGET_USD at launch), so Modal
    kills the container even if everything above failed. max_containers=1, no retries, no warm pool,
    no web endpoint: when the function returns, nothing is left running.
 6. The workspace spending limit in Modal's billing settings (set by the account owner) caps everything.

Weights live in the "freefield-models" volume (persistent: downloaded once, reused by every run);
outputs in "ayodhya-lab", copied back to teaser/studio/bench/results/<run_id>.
"""
from __future__ import annotations

import json
import os
import shutil
import sys
import threading
import time
from pathlib import Path

import modal

HERE = Path(__file__).resolve().parent
STUDIO = HERE.parent
FREEFIELD = Path(os.environ.get("FREEFIELD_DIR", "/home/user/neuregex/freefield"))
sys.path.insert(0, str(HERE))
if modal.is_local():
    sys.path.insert(0, str(FREEFIELD))
    sys.path.insert(0, str(FREEFIELD / "lab"))
else:
    sys.path.insert(0, "/freefield")
    sys.path.insert(0, "/freefield/lab")

import budget  # noqa: E402
from infra.common import build_image, ensure_models, hf_secret, models_volume, start_comfyui  # noqa: E402

GPU = os.environ.get("AYODHYA_GPU", "L40S")
BUDGET_USD = float(os.environ.get("AYODHYA_BUDGET_USD", "6.6"))
if GPU not in budget.GPU_USD_PER_H:
    raise SystemExit(f"AYODHYA_GPU must be one of {sorted(budget.GPU_USD_PER_H)}")
HARD_TIMEOUT_S = max(600, min(budget.hard_timeout_s(BUDGET_USD, GPU), 4 * 3600))

app = modal.App("ayodhya-lab")
lab_volume = modal.Volume.from_name("ayodhya-lab", create_if_missing=True)
# the Apache-2.0 models are not gated; only FLUX 3 Klein and LTX-2.5 need the "huggingface" secret (AYODHYA_HF=1)
FETCH_SECRETS = [hf_secret] if os.environ.get("AYODHYA_HF", "0") == "1" else []
image = (build_image()
         .add_local_dir(STUDIO / "apps", "/ayodhya/apps")
         .add_local_file(HERE / "budget.py", "/root/budget.py"))


def _apps_dir() -> Path:
    """Freefield's apps with ours laid over them, in one folder the lab can read."""
    merged = Path("/tmp/apps")
    if not merged.exists():
        shutil.copytree("/freefield/apps", merged)
        for d in Path("/ayodhya/apps").iterdir():
            shutil.copytree(d, merged / d.name, dirs_exist_ok=True)
    return merged


def _missing(models: list[dict]) -> dict[str, str]:
    out = {}
    for m in models:
        name = m["file"].rsplit("/", 1)[-1]
        p = Path("/models") / m["dir"] / name
        if not (p.exists() and p.stat().st_size > 0):
            out[name] = f"{m['repo']}: not in the volume (run fetch first)"
    return out


@app.function(image=image, volumes={"/models": models_volume}, secrets=FETCH_SECRETS,
              cpu=budget.FETCH_CPU_CORES, memory=budget.FETCH_MEM_GIB * 1024, timeout=3 * 3600, retries=0,
              max_containers=1)
def fetch(cases: list[dict]) -> dict:
    """CPU only: download every weight file the cases need into the persistent volume."""
    from core import models_for_cases
    needed = models_for_cases(cases, _apps_dir())
    t0 = time.time()
    fetched, failed = ensure_models(needed)
    if fetched:
        models_volume.commit()
    gb = sum(m.get("gb", 0) for m in needed)
    got = set(fetched)
    fetched_gb = sum(m.get("gb", 0) for m in needed if m["file"].rsplit("/", 1)[-1] in got)
    return {"files": len(needed), "gb": round(gb, 1), "fetched": fetched, "fetched_gb": round(fetched_gb, 1),
            "failed": failed, "seconds": round(time.time() - t0)}


@app.function(image=image, gpu=GPU, volumes={"/models": models_volume, "/lab": lab_volume},
              cpu=budget.GPU_CPU_CORES, memory=budget.GPU_MEM_GIB * 1024, timeout=HARD_TIMEOUT_S, retries=0, max_containers=1, scaledown_window=2)
def run(cases: list[dict], run_id: str, assets: dict[str, bytes], budget_usd: float) -> dict:
    from core import Lab, in_run_order, models_for_cases
    t0 = time.time()
    spent = lambda: budget.usd(time.time() - t0, GPU)  # noqa: E731

    def watchdog() -> None:
        while True:
            if spent() >= budget_usd:
                print(f"BUDGET REACHED (${spent():.2f} of ${budget_usd:.2f}): ending the container now", flush=True)
                lab_volume.commit()
                os._exit(3)
            time.sleep(5)
    threading.Thread(target=watchdog, daemon=True).start()

    apps = _apps_dir()
    missing = _missing(models_for_cases(cases, apps))
    assets_dir = Path("/tmp/assets")
    assets_dir.mkdir(exist_ok=True)
    for name, data in assets.items():
        (assets_dir / name).parent.mkdir(parents=True, exist_ok=True)
        (assets_dir / name).write_bytes(data)
    # "lab:<run_id>/<case_id>" = the first output of an earlier run on the volume (kept out of the public repo)
    for case in cases:
        for k, v in list(case.get("values", {}).items()):
            if isinstance(v, str) and v.startswith("lab:"):
                src_dir = Path("/lab") / v[len("lab:"):]
                files = sorted(p for p in src_dir.glob("*") if p.is_file() and p.suffix in (".png", ".mp4", ".webp"))
                if not files:
                    raise RuntimeError(f"{case['id']}: nothing at {src_dir}")
                name = v[len("lab:"):].replace("/", "__") + files[0].suffix
                shutil.copy(files[0], assets_dir / name)
                case["values"][k] = "asset:" + name
    out_dir = Path("/lab") / run_id
    results, skipped, stopped = [], [], None
    proc = start_comfyui(8188, os.environ.get("AYODHYA_COMFY_ARGS", ""), log_path="/tmp/comfy.log")
    try:
        lab = Lab("http://127.0.0.1:8188", Path("/comfyui/input"), Path("/comfyui/output"), out_dir,
                  apps_dir=apps, assets_dir=assets_dir, on_case_done=lab_volume.commit, missing=missing,
                  comfy_pid=proc.pid, comfy_log=Path("/tmp/comfy.log"))
        for case in in_run_order(cases):
            need = budget.usd(budget.case_seconds(case, GPU), GPU)
            if spent() + need > budget_usd:
                stopped = f"stopped before {case['id']}: ${spent():.2f} spent + ~${need:.2f} > ${budget_usd:.2f}"
                print(stopped, flush=True)
                break
            r = lab.run_all([case], last=False)[0]
            r["usd_after"] = round(spent(), 3)
            results.append(r)
        done = {r["id"] for r in results}
        skipped = [c["id"] for c in cases if c["id"] not in done]
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=30)
        except Exception:
            proc.kill()
    summary = {"run_id": run_id, "gpu": GPU, "gpu_seconds": round(time.time() - t0),
               "usd_estimate": round(spent(), 2), "budget_usd": budget_usd, "stopped": stopped,
               "ok": sum(r["status"] == "ok" for r in results), "failed": sum(r["status"] != "ok" for r in results),
               "skipped": skipped, "missing_models": missing}
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    lab_volume.commit()
    return summary


@app.function(volumes={"/models": models_volume, "/lab": lab_volume}, cpu=1, timeout=600)
def _usage() -> dict:
    def size(root: str) -> list[tuple[str, float]]:
        rows = []
        for p in Path(root).rglob("*"):
            if p.is_file():
                rows.append((str(p), p.stat().st_size / 1e9))
        return sorted(rows, key=lambda r: -r[1])
    return {"models": size("/models"), "lab": size("/lab")}


@app.function(volumes={"/models": models_volume, "/lab": lab_volume}, cpu=1, timeout=600)
def _remove(path: str) -> str:
    p = Path(path)
    if not (str(p).startswith("/models/") or str(p).startswith("/lab/")) or ".." in p.parts:
        return f"refused: {path} is not under /models or /lab"
    if not p.exists():
        return f"not found: {path}"
    shutil.rmtree(p) if p.is_dir() else p.unlink()
    models_volume.commit()
    lab_volume.commit()
    return f"removed {path}"


def _load(cases_path: str, only: str) -> list[dict]:
    cases = json.loads(Path(cases_path).read_text(encoding="utf-8"))["cases"]
    if only:
        sys.path.insert(0, str(FREEFIELD / "lab"))
        import core
        keep, by_id, todo = set(), {c["id"]: c for c in cases}, only.split(",")
        while todo:   # the chosen cases plus every case they read from
            cid = todo.pop()
            if cid in by_id and cid not in keep:
                keep.add(cid)
                todo += core.reads(by_id[cid])
        cases = [c for c in cases if c["id"] in keep]
    return cases


def _assets(cases: list[dict]) -> dict[str, bytes]:
    names = {v[len("asset:"):] for c in cases for v in c.get("values", {}).values()
             if isinstance(v, str) and v.startswith("asset:")}
    root = STUDIO / "bench" / "assets"
    missing = [n for n in names if not (root / n).exists()]
    if missing:
        raise SystemExit(f"assets missing from {root}: {missing}")
    return {n: (root / n).read_bytes() for n in names}


def _download(run_id: str) -> Path:
    dest = STUDIO / "bench" / "results" / run_id
    n = 0
    for entry in lab_volume.iterdir(f"/{run_id}", recursive=True):
        if int(entry.type) != 1:
            continue
        rel = entry.path.lstrip("/")[len(run_id) + 1:]
        target = dest / rel
        if target.exists() and target.stat().st_size == entry.size:
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        with open(target, "wb") as f:
            for chunk in lab_volume.read_file(entry.path):
                f.write(chunk)
        n += 1
    print(f"{n} files -> {dest}")
    return dest


LEDGER = STUDIO / "bench" / "spend_ledger.json"
TOTAL_CAP_USD = float(os.environ.get("AYODHYA_TOTAL_CAP_USD", "7.0"))   # the user's authorised total


def _ledger() -> dict:
    """The spend ledger lives on the ayodhya-lab volume, so every run (this computer, CI) sees the same total."""
    try:
        led = json.loads(b"".join(lab_volume.read_file("/spend_ledger.json")).decode("utf-8"))
    except Exception:
        led = json.loads(LEDGER.read_text(encoding="utf-8")) if LEDGER.exists() else {"batches": []}
    led["cap_usd"] = TOTAL_CAP_USD
    return led


def _save_ledger(led: dict) -> None:
    import io
    data = json.dumps(led, indent=1).encode("utf-8")
    with lab_volume.batch_upload(force=True) as up:
        up.put_file(io.BytesIO(data), "/spend_ledger.json")
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    LEDGER.write_bytes(data)


def _modal_cli(*args: str) -> str:
    import subprocess
    try:
        r = subprocess.run(["modal", *args], capture_output=True, text=True, timeout=120)
        return r.stdout if r.returncode == 0 else f"(modal {' '.join(args)} failed: {r.stderr.strip()[:300]})"
    except Exception as e:
        return f"(modal {' '.join(args)} unavailable: {e})"


@app.local_entrypoint()
def main(cases: str = str(STUDIO / "bench" / "cases.round1.json"), only: str = "",
         budget_usd: float = BUDGET_USD, run_id: str = "", batch: str = "", yes: bool = False):
    """budget_usd is this batch's limit for everything it bills: the weight download and the GPU container."""
    chosen = _load(cases, only)
    if budget_usd > BUDGET_USD:
        raise SystemExit(f"--budget-usd {budget_usd} is above AYODHYA_BUDGET_USD={BUDGET_USD}, which sets "
                         f"Modal's hard timeout. Launch with AYODHYA_BUDGET_USD={budget_usd} instead.")
    led = _ledger()
    spent = sum(b["charged_usd"] for b in led["batches"])
    if spent + budget_usd > TOTAL_CAP_USD + 1e-9:
        raise SystemExit(f"refused: ${spent:.2f} already recorded + this batch's ${budget_usd:.2f} would pass the "
                         f"authorised total of ${TOTAL_CAP_USD:.2f}. Ask the user before raising it.")
    p = budget.plan(chosen, GPU)
    print(f"{p['cases']} cases on {GPU}: estimate ~${p['usd']:.2f} GPU+CPU+memory; batch limit ${budget_usd:.2f}; "
          f"recorded so far ${spent:.2f} of ${TOTAL_CAP_USD:.2f}")
    if p["usd"] > budget_usd and not yes:
        raise SystemExit("estimate is above the batch limit: choose fewer cases (--only) or a smaller size")
    assets = _assets(chosen)
    t_fetch = time.time()
    f = fetch.remote(chosen)
    fetch_usd = (time.time() - t_fetch + 60) * (budget.FETCH_CPU_CORES * budget.CPU_USD_PER_CORE_S
                                               + budget.FETCH_MEM_GIB * budget.MEM_USD_PER_GIB_S) * budget.MARGIN
    print(f"weights: {f['files']} files, {f['gb']} GB in the volume, {f['fetched_gb']} GB downloaded now "
          f"in {f['seconds']}s (~${fetch_usd:.3f} CPU)")
    for name, why in f["failed"].items():
        print(f"  missing {name}: {why}")
    run_id = run_id or time.strftime("r%Y%m%d-%H%M%S")
    gpu_limit = round(budget_usd - fetch_usd, 3)
    if gpu_limit <= 0.05:
        raise SystemExit("the download used the batch limit; nothing more runs")
    try:
        summary = run.remote(chosen, run_id, assets, gpu_limit)
    except Exception as e:   # watchdog exit or Modal timeout: charge the whole GPU limit to be safe
        summary = {"run_id": run_id, "error": f"{type(e).__name__}: {e}", "usd_estimate": gpu_limit}
    try:
        dest = _download(run_id)
    except Exception as e:
        print(f"nothing to download: {e}")
        dest = STUDIO / "bench" / "results" / run_id
    charged = round(fetch_usd + summary.get("usd_estimate", gpu_limit), 3)
    entry = {"batch": batch or run_id, "run_id": run_id, "date": time.strftime("%Y-%m-%d %H:%M"), "gpu": GPU,
             "cases": [c["id"] for c in chosen], "limit_usd": budget_usd, "fetch_usd": round(fetch_usd, 3),
             "gpu_seconds": summary.get("gpu_seconds"), "gpu_container_usd": summary.get("usd_estimate"),
             "charged_usd": charged, "ok": summary.get("ok"), "failed": summary.get("failed"),
             "skipped": summary.get("skipped"), "stopped": summary.get("stopped"), "error": summary.get("error")}
    led["batches"].append(entry)
    led["recorded_total_usd"] = round(sum(b["charged_usd"] for b in led["batches"]), 3)
    _save_ledger(led)
    # what Modal itself bills (may lag by an hour or so) and proof that nothing is left running
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "modal_billing_today.txt").write_text(_modal_cli("billing", "report", "--for", "today", "--show-resources"),
                                                  encoding="utf-8")
    (dest / "modal_apps_after.txt").write_text(_modal_cli("app", "list"), encoding="utf-8")
    print(json.dumps(entry, indent=1))
    print(f"recorded total ${led['recorded_total_usd']:.2f} of ${TOTAL_CAP_USD:.2f}; Modal's own bill: "
          f"{dest / 'modal_billing_today.txt'}")


@app.local_entrypoint()
def fetch_only(cases: str = str(STUDIO / "bench" / "cases.round1.json"), only: str = ""):
    print(json.dumps(fetch.remote(_load(cases, only)), indent=2))


@app.local_entrypoint()
def storage():
    u = _usage.remote()
    for vol, rows in u.items():
        print(f"{vol}: {sum(r[1] for r in rows):.1f} GB in {len(rows)} files")
        for path, gb in rows[:25]:
            print(f"  {gb:7.2f} GB  {path}")


@app.local_entrypoint()
def prune(path: str):
    print(_remove.remote(path))


@app.local_entrypoint()
def pull(run_id: str):
    """Copy a run back, with the shared ledger and Modal's own billing report (no container is started)."""
    dest = _download(run_id)
    led = _ledger()
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    LEDGER.write_text(json.dumps(led, indent=1), encoding="utf-8")
    (dest / "modal_billing_today.txt").write_text(_modal_cli("billing", "report", "--for", "today", "--show-resources"),
                                                  encoding="utf-8")
    (dest / "modal_billing_month.txt").write_text(_modal_cli("billing", "summary"), encoding="utf-8")
    (dest / "modal_apps_after.txt").write_text(_modal_cli("app", "list"), encoding="utf-8")


@app.local_entrypoint()
def record(run_id: str, batch: str, charged_usd: float, note: str = ""):
    """Add a batch to the shared ledger by hand (a run whose ledger entry was lost), from Modal's bill."""
    led = _ledger()
    led["batches"].append({"batch": batch, "run_id": run_id, "date": time.strftime("%Y-%m-%d %H:%M"),
                           "charged_usd": charged_usd, "note": note})
    led["recorded_total_usd"] = round(sum(b["charged_usd"] for b in led["batches"]), 3)
    _save_ledger(led)
    print(json.dumps(led, indent=1))
