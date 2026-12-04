# GPU benchmark on Modal: setup, spending controls, commands

**Status (4 Dec 2026):**
- Written, and checked locally: the runner loads, prices the plan and refuses bad settings.
- **Not run on Modal yet**: no Modal account is connected. Nothing has been spent.

## What it costs

| Run | Cases | GPU estimate (L40S) | With 30% reserve |
| --- | --- | --- | --- |
| Round 1, all eight priority tests | 37 | ~138 min, **~$4.94** | **$7.06** |
| Smoke test (one still and one LTX clip) | 2 | ~8 min, ~$0.27 | $0.39 |

- Weight download is on a CPU container, about 129 GB once, estimated at under $0.50.
- Modal Starter gives US$30 of compute a month at no charge, so round 1 fits inside the free credit.
- The estimate uses padded planning times (`budget.py`); round 1 replaces them with measured ones.
- Rates are Modal list prices as of 4 Dec 2026, billed per second: L40S $1.95/h, A100-80GB $2.50/h,
  H100 $3.95/h, plus 10% for the CPU and memory billed beside the GPU.

Price any plan for free:

    python3 -I teaser/studio/modal/budget.py teaser/studio/bench/cases.round1.json --budget-usd 7

## Spending controls

1. **Priced before it starts.** The run refuses to start if the estimate is above `--budget-usd`.
2. **Weights download on CPU only.** No GPU bills while they arrive. The GPU container never downloads:
   a case whose weights are missing is skipped.
3. **Checked before every case.** The GPU container stops cleanly when the money spent plus the next
   case's estimate would pass the budget.
4. **Watchdog.** It ends the container the moment the spend reaches the budget, even mid-case.
5. **Modal hard timeout from the budget.** Set with `AYODHYA_BUDGET_USD`, e.g. $7 on an L40S = 196 min,
   with a ceiling of 4 h. Also: `max_containers=1`, `retries=0`, no warm pool, no web endpoint.
6. **Workspace limit.** The Modal workspace spending limit, set by the account owner, caps everything.
7. **Storage is managed:**
   - weights stay in the `freefield-models` volume, downloaded once and reused;
   - outputs go to `ayodhya-lab`;
   - `::storage` lists both and `::prune` deletes a file or folder.

## Where to run it

Modal's client reaches Modal only over gRPC, and the outbound proxy of the Claude Code cloud environment
does not carry gRPC (tested 4 Dec: the sign-in hangs before it reaches Modal). So run Modal from a computer
with ordinary internet access:
- the user's own computer, connected to the session through Remote Control (Claude desktop app, Settings,
  Claude Code, Remote Control), so that Claude runs the commands there;
- or the user running the commands below themselves.

## Connecting the account (the owner does this; never paste a token or card number into chat)

1. **Create the Modal workspace** at modal.com.
   - The Starter plan is free and includes US$30 a month of compute.
   - Modal asks for a payment card to use compute. Enter it only on modal.com.
   - In the workspace's usage and billing settings, set a **spending limit**. US$30 keeps the trial
     inside the free credit. Use whatever menu name Modal shows; I could not check its current label
     without an account.
2. **Hugging Face** (only for FLUX 3 Klein and LTX-2.5; the Apache-2.0 models need nothing):
   - sign in at huggingface.co;
   - accept the licence on the pages of `black-forest-labs/flux-3-image-klein-comfy` and `Lightricks/LTX-2.5`;
   - create a **read** access token.
3. **Give Modal the Hugging Face token.** In the Modal dashboard, go to Secrets and create a secret named
   exactly `huggingface` with one key, `HF_TOKEN`. It stays inside Modal.
4. **Let this cloud environment start Modal jobs.** In Modal, go to Settings, then API Tokens, and create a
   new token used only for this trial. Then:
   - Open this Claude Code environment's settings (the environment menu in the session title bar, then
     Edit).
   - Add two **environment variables**: `MODAL_TOKEN_ID` and `MODAL_TOKEN_SECRET`.
   - Start a new session, which picks them up.
   - Note: environment variables are readable by anyone who uses this environment and by commands in its
     sessions. That is why the token should be used only for this trial, and revoked in Modal when the
     trial ends.
   - **Alternative**: run the commands below on your own computer after `pip install modal` and
     `modal token new`; the token never leaves your computer.
5. **Confirm the budget in chat.** Reply with the amount you approve (e.g. "approve round 1 on Modal, up
   to US$7"). Nothing runs before that.

## Commands (run from the repository root)

    export FREEFIELD_DIR=/path/to/neuregex/freefield      # Freefield checkout (MIT), pinned ComfyUI image
    AYODHYA_BUDGET_USD=0.4 modal run teaser/studio/modal/ayodhya_lab.py --only k-eye-macro-a,v-eye-ltx --budget-usd 0.4
    AYODHYA_BUDGET_USD=7   modal run teaser/studio/modal/ayodhya_lab.py --budget-usd 7
    modal run teaser/studio/modal/ayodhya_lab.py::storage
    modal run teaser/studio/modal/ayodhya_lab.py::prune --path /models/diffusion_models/<file>
    modal run teaser/studio/modal/ayodhya_lab.py::pull --run-id <run_id>

Results come back to `teaser/studio/bench/results/<run_id>/`, which holds:
- `results.jsonl`: seconds, peak VRAM and status per case;
- `summary.json`: GPU seconds, spend estimate and what was skipped;
- the outputs themselves.

Media files are git-ignored; selected frames and the proof cut are committed.

The first run also builds the container image, from Freefield's pinned ComfyUI commit and custom
nodes. The build runs on Modal's CPU builders and is cached for later runs.

## RunPod fallback

If Modal is unsuitable, use `teaser/studio/runpod/pod_batch.sh`:
- it runs inside a pod started from Freefield's public image;
- it has a wall-clock limit;
- the pod stops itself when the batch ends.

RunPod is prepaid, so load only the approved amount. It is not tested yet either.
