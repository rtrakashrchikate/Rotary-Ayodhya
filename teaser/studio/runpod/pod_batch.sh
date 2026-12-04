#!/usr/bin/env bash
# Fallback to Modal: run the Ayodhya benchmark on a RunPod pod started from Freefield's public image
# (ghcr.io/neuregex/freefield:latest, see Freefield docs/cloud-gpus.md). Run it in the pod's web terminal
# after copying this repo's teaser/studio folder to /workspace/studio:
#
#   MAX_MINUTES=150 bash /workspace/studio/runpod/pod_batch.sh /workspace/studio/bench/cases.round1.json
#
# Spending controls:
#   - the batch runs under `timeout`: after MAX_MINUTES (default 150) it is killed, whatever it is doing;
#   - when the batch ends, for any reason, the pod stops itself (runpodctl stop pod), so the GPU stops billing;
#     the volume disk is still billed while the pod is stopped: terminate the pod in the console to end that;
#   - set a spend limit on the RunPod account and load only the credit you approved (RunPod is prepaid).
# Not tested yet: no RunPod account is connected. Modal (teaser/studio/modal) is the first choice.
set -euo pipefail
CASES=${1:?usage: pod_batch.sh <cases.json>}
MAX_MINUTES=${MAX_MINUTES:-150}
STUDIO=$(cd "$(dirname "$0")/.." && pwd)
DATA=${FREEFIELD_DATA:-/workspace/freefield}
RUN_ID=${RUN_ID:-r$(date +%Y%m%d-%H%M%S)}
OUT="$STUDIO/bench/results/$RUN_ID"

stop_pod() {
  echo "batch finished or stopped; stopping the pod so the GPU stops billing"
  if [ -n "${RUNPOD_POD_ID:-}" ] && command -v runpodctl >/dev/null; then runpodctl stop pod "$RUNPOD_POD_ID"; fi
}
trap stop_pod EXIT

cp -r "$STUDIO"/apps/. /freefield/apps/            # our Wan 2.2 apps next to Freefield's
python - "$CASES" "$DATA/models" <<'EOF'                # weights the cases need, into the pod's volume
import json, sys, shutil
from pathlib import Path
sys.path[:0] = ["/freefield", "/freefield/lab"]
from core import models_for_cases
from huggingface_hub import hf_hub_download
cases = json.loads(Path(sys.argv[1]).read_text())["cases"]
root = Path(sys.argv[2])
for m in models_for_cases(cases, Path("/freefield/apps")):
    dest = root / m["dir"] / m["file"].rsplit("/", 1)[-1]
    if dest.exists() and dest.stat().st_size:
        continue
    dest.parent.mkdir(parents=True, exist_ok=True)
    try:
        shutil.move(hf_hub_download(m["repo"], m["file"], local_dir=root / ".incoming"), dest)
        print("fetched", dest.name)
    except Exception as e:
        print("MISSING", dest.name, type(e).__name__, str(e)[:160])
EOF
until curl -sf http://127.0.0.1:8188/system_stats >/dev/null; do sleep 5; done   # the image's ComfyUI
timeout --kill-after=30 "$((MAX_MINUTES * 60))" \
  python /freefield/lab/core.py --url http://127.0.0.1:8188 --comfy-dir /comfyui --cases "$CASES" --out "$OUT" || true
echo "results: $OUT (download them before terminating the pod)"
