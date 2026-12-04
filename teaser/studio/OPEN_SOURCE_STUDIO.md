# Open-source AI film studio for अयोध्या: findings and three production scenarios

4 Dec 2026. Higgsfield purchase suspended (decision D19). Approved creative decisions are unchanged (D18).
Nothing was bought and no GPU was rented. Every "tested" below was run in this cloud container; every speed or price
not marked *measured by us* comes from the repository's own published measurements or the sources at the end.

## 0. Trial approved (4 Dec): what is ready, and the revised estimate

The user approved the open-source architecture for a practical trial; Higgsfield stays suspended.
Ready, at no cost:

| Item | Where | State |
| --- | --- | --- |
| Wan 2.2 image-to-video and first/last-frame apps (official ComfyUI templates, Apache-2.0 weights) | `apps/wan22-i2v`, `apps/wan22-flf` | Pass Freefield's validator. **Not run on a GPU yet** |
| Round-1 benchmark: 37 cases over the 8 priority tests, plus an Apache-only chain | `bench/round1.py` → `bench/cases.round1.json` | Valid against every app's inputs |
| Modal runner with spending controls | `modal/ayodhya_lab.py`, `modal/budget.py`, `modal/README.md` | Loads and prices locally. **Not run on Modal: no account yet** |
| RunPod fallback (self-stopping pod, wall-clock limit) | `runpod/pod_batch.sh` | Syntax-checked only |
| Exact checkpoint licences | `LICENCES.md` | Checked on the model cards and licence texts |

Round 1 is estimated at ~138 L40S minutes, **~US$4.94, US$7.06 with the 30% reserve**, inside Modal Starter's free
US$30 a month. It replaces the US$25 bake-off of section 7.

The campaign is now the user's 15 videos: 405 s of finished runtime. They are cut from one reusable
footage library of about 190 s of newly generated picture (section 7 is superseded; the list is in
`tools/campaign_compute.py`). Revised planning figures, to be replaced by round-1 measurements:

| Scenario | Estimate | With 30% reserve |
| --- | --- | --- |
| B, open source | about 73 L40S h + 43 H100 h: US$162 on Vast.ai, US$194 on RunPod, US$333 on Modal | US$232 / US$277 / US$476 |
| C, hybrid | ~3,200 Higgsfield credits plus GPU US$122–250 | — |
| Higgsfield alone | ~12,900 credits | — |

## 1. Verdict

- **Generation backbone: ComfyUI with Freefield's app workflows**, run on a rented GPU when needed.
  Freefield is a genuine self-hosted studio (MIT): 120 Higgsfield-style apps, each one a ComfyUI workflow on open weights,
  with published GPU timings and VRAM. It is not a front end to a paid API.
- **Deterministic layer stays as it is:** Remotion (titles, Marathi typography, cards, assembly), FFmpeg (grade, grain,
  loudness, encodes), Blender (3D relief wall and proscenium, camera paths, depth passes). These run here at no cost.
- **Models:** Wan 2.2 (Apache-2.0) for first-and-last-frame, camera control and hero motion; LTX-2.5 (free below
  $10M revenue) for fast drafts, transitions and morphs; FLUX Klein and Qwen-Image-Edit for keyframes and character
  consistency; SeedVR2 (Apache-2.0) for upscaling.
- **Nothing generative runs in this container.** It has no GPU (CPU only, 14 GB RAM). Every diffusion step needs an
  external GPU of 24 GB or more; Freefield recommends a 48 GB L40S, which runs every app.
- **Quality versus Kling 4.0, Seedance 2.5 and Veo 3.1 is not yet known.** It must be measured in the bake-off (section 9)
  before any scenario is chosen. My expectation, to be tested: close on landscapes, atmosphere and transitions;
  weaker on faces and complex human motion.
- **Recommended next step:** a $25 open-source bake-off on rented GPU (about 8 GPU hours), against the same six shots
  in Higgsfield. Then pick scenario B or C on evidence.

## 2. Repositories reviewed

| Repository | What it really is | Licence | Free and self-hosted? | Decision |
|---|---|---|---|---|
| neuregex/freefield | 120 ComfyUI workflow apps on open weights; Node studio; Docker image for RunPod, Vast.ai, Modal or own GPU; published lab runs (48 runs, 710/733 cases ok) | MIT | Yes (needs a GPU) | **Adopt as backbone.** Cloned; Node deps installed; `validate` 120 apps, 0 errors; tests 86/86 pass |
| Comfy-Org/ComfyUI | The node-graph engine everything runs on | GPL-3.0 (used as a service, no code copied) | Yes | **Adopt.** v0.47.0 installed with CPU PyTorch; server starts; 1,104 node types |
| Wan-Video/Wan2.2 | Open video model family (A14B I2V/T2V, 5B TI2V, Fun Camera, FLF, VACE, Animate) | Apache-2.0 | Yes | **Adopt** for hero motion, first-and-last-frame and camera control |
| Lightricks/LTX-2 | Fast open audio-video model (LTX-2.5 in Freefield) | LTX-2 Community: free below $10M annual revenue | Yes | **Adopt** for drafts, transitions, morphs |
| QwenLM/Qwen-Image | Open image and image-edit model (angles, relight, edits) | Apache-2.0 | Yes | **Adopt** for multi-angle sheets and relighting |
| black-forest-labs/flux | FLUX image models | Per weight set: FLUX.2 Klein 4B Apache-2.0; FLUX 3 Klein "Kommunity" free below $5M revenue; FLUX dev and Klein 9B non-commercial | Yes | **Adopt only Apache or Kommunity weights**; never the non-commercial ones |
| OpenMontageInc/OpenMontage | Agentic video pipeline; mostly routes to paid APIs | AGPL-3.0 | Partly | **Do not adopt.** Duplicates our pipeline; copy no code. Ideas already noted (shot QC, grade presets) |
| FireRedTeam/FireRed-OpenStoryline | Edits existing footage into vlog-style reels; needs a paid LLM and vision model | Apache-2.0 (bundled music: no stated licence) | No (paid LLM) | Installed earlier. **Marketing reels from stage footage only**, if a model provider is approved |
| ahujasid/mcp-for-blender | Claude ↔ Blender bridge | GPL-3.0 | Yes (its 3D and video generators are paid) | **Adopt** for set previs, camera paths and depth passes. Installed; Blender 5.3; telemetry off; tested |
| remotion-dev/skills | Remotion's official agent skills | Remotion licence | Yes | **Already installed** in `editing/remotion`, identical to upstream |
| higgsfield-ai/higgsfield-video-engineer | Code-drawn stylised films (felt, paper, clay) with its own renderer | MIT | Yes | **Do not adopt.** Not photoreal; off-style for D11 |
| jutsuhq/open-source-higgsfield | A CC0 list of 117 community projects from ComfyUI's October 2026 challenge | CC0 | n/a (a list) | Reading list only; nothing to install |
| wide-trace/open-higgsfield | Next.js UI that calls a paid platform key; 38 hosted models | **No licence file** | **No** (paid key) | **Reject:** no licence means no right to reuse, and it is not free |

**Security notes:**
- Freefield's one-click templates use referral links (harmless) and expose the GPU behind a link and passcode. Build from
  its Dockerfile, keep the link private, and terminate pods after use.
- No repository is vendored into our repo. All live outside it in `/home/user/<owner>/<repo>`.
- No keys are stored anywhere. Hugging Face tokens for gated licences go into the GPU host's secret store, never into git.

## 3. Licences that matter for this campaign

Assessed for the Rotary Club of Pune Deccan Gymkhana, a non-profit, as the user of the models and Remotion.

| Component | Commercial and promotional use | Condition |
|---|---|---|
| Wan 2.2, Qwen-Image, SeedVR2, FLUX.2 Klein 4B | Yes | Apache-2.0 |
| LTX-2.x | Yes | Free below $10M annual revenue (affiliates counted) |
| FLUX 3 Klein (Kommunity) | Yes | Free below $5M annual revenue; outputs only, not redistribution |
| MiniMax H3 (Freefield `h3-video`, `extend-video`) | Unverified | Read the MiniMax H3 Community License before any use |
| Remotion | Yes | Free licence covers non-profits; Remotion may ask for proof of status. If the commissioning party is the production company, check the company-licence rule |
| ComfyUI (GPL-3.0), Blender (GPL) | Yes | Outputs are ours; we do not redistribute modified code |
| ChatGPT images (existing subscription) | Yes, under OpenAI's terms | As references and keyframes only; no film-cast likeness, logos or posters (standing rule) |

## 4. What runs where

| Task | In this container (no cost) | Needs an external GPU |
|---|---|---|
| Remotion assembly, Marathi typography, titles, cards | Yes (tested: animatics rendered) | |
| FFmpeg grade, grain, halation, loudness, encodes | Yes | |
| Blender 3D sets, camera paths, depth and normal passes | Yes, CPU rendering (tested: MCP bridge answers) | Faster with one |
| Shot QC: scene and flicker detection (PySceneDetect) | Yes (tested) | |
| Freefield studio, validation, workflow management | Yes (tested) | |
| ComfyUI server and workflow checks | Yes (tested, no weights loaded) | |
| Any image or video generation, upscaling, LoRA training | No | **Yes:** 24 GB minimum, 48 GB L40S recommended, H100 for full-quality Wan |

## 5. Open workflows for each capability

All node types below are present in our ComfyUI 0.47.0. Checked with `tools/check_comfy_workflows.py`: 110 of 120
Freefield workflows use only built-in nodes. The other 10 need the ComfyUI-LTXVideo pack, which Freefield's image already
includes.

| Need | Open route | Freefield app | Notes |
|---|---|---|---|
| Consistent characters | FLUX Klein reference editing; Qwen-Image-Edit multi-angle; Wan Phantom subject; optional LoRA per character (Ram, Sita, Lakshman, Hanuman, Vanara elder) | `character`, `character-3`, `angles` | Character sheets from ChatGPT references then locked; LoRAs if drift persists |
| First and last frame | `WanFirstLastFrameToVideo` (Wan 2.2); LTX guide frames | `transitions`, `morph` | Our S03, S15 and S23 links |
| Gold-to-life morph | Blender-rendered gold relief still → living keyframe (same pose) → Wan FLF; LTX transition LoRA as challenger; Remotion for the light sweep | `morph`, `transitions` | Same method we planned for Kling |
| Cinematic camera control | Wan 2.2 Fun Camera; Uni3C; Wan Fun Control driven by **Blender depth passes** of our own camera path | `camera-moves`, `shots`, `zooms` | Blender makes moves exact and repeatable |
| Image-to-video | Wan 2.2 A14B I2V (hero); LTX-2.5 I2V (draft) | `video`, `cinema-video` | |
| Upscaling | SeedVR2 3B (Apache-2.0) to 2160×3840 | `upscale-video`, `upscale` | Replaces Topaz ($59) |
| Relighting and angles | Qwen-Image-Edit 2509 + Relight LoRA | `relight`, `angles` | For continuity fixes |
| Temporary music and SFX | Open audio apps | `sfx`, `music` | Temp only; the approved original score stays |

## 6. GPU options (prices are Nov–Dec 2026 snapshots; check before renting)

| Source | GPU | Price | Fit |
|---|---|---|---|
| Kaggle | 2 × T4 (16 GB each) | Free, about 30 h a week, 12 h sessions | Small models only (LTX lite, Wan 5B, 4-step Wan); slow; notebook-based |
| Google Colab free | T4, no fixed quota | Free | Overflow only |
| Modal Starter | Any, billed per second | $30 free credit a month, then L40S ≈ $1.95/h, H100 ≈ $3.95/h | Freefield's native target; good for bursts |
| Lightning AI | Varies | Free hours disputed between sources | Verify before relying on it |
| Vast.ai | L40S ≈ $0.80/h median, H100 ≈ $1.93/h median, RTX 4090 ≈ $0.50/h | Marketplace, reliability varies | Cheapest; Freefield template |
| RunPod Community | L40S ≈ $0.79/h, H100 SXM ≈ $2.69/h, RTX 4090 ≈ $0.34/h | Stable | Freefield one-click template |

## 7. The 15-video campaign used for costing (SUPERSEDED on 4 Dec by the user's list; see section 0)

| # | Video | New generated seconds |
|---|---|---|
| V01 | 90 s master teaser | 70 |
| V02, V03 | 30 s and 15 s cuts | 5 each |
| V04–V08 | Character and story reels, 30 s each: Ram, Sita, Lakshman, Hanuman, the Vanara host and setu | 20 each |
| V09–V11 | Cause films, 30 s each: Gift of Life, Breathing Hope, Happy School (mostly real material) | 8 each |
| V12–V14 | Countdown and last-seats reels, 20 s each | 8 each |
| V15 | Rath yatra invitation, 30 s | 10 |
| | **Total** | **238 s ≈ 48 clips of 5 s** |

Model (`tools/campaign_compute.py`, editable):
- 8 LTX draft takes per clip, 4 fast-Wan takes, and 3 full-quality Wan takes on the 40% of clips that are hero shots;
- 1.5 upscale passes per clip;
- 1,500 stills and 300 edits;
- 6 optional LoRAs;
- 35% overhead for downloads, cold starts and failures.

**Compute need: about 85 L40S hours + 47 H100 hours.**

## 8. Three production scenarios

| | **A. Completely free** | **B. Open source on rented GPU** | **C. Hybrid (recommended if the bake-off confirms)** |
|---|---|---|---|
| What | Kaggle + Colab + Modal's $30/month + ChatGPT keyframes; all editing local | Freefield/ComfyUI on Vast.ai or RunPod; ChatGPT keyframes; all editing local | Open source for keyframes, environments, atmosphere, transitions, drafts and upscaling; Higgsfield (Kling 4.0 / Seedance 2.5) only for faces and complex human motion (about 25% of seconds) |
| Cash cost | **$0** | **$181–216** (Vast.ai to RunPod), **$258–308 with 30% reserve**; Modal would be $375 / $535 | GPU $136–162 + Higgsfield ≈ 4,000 credits (2 months Ultra, $228) = **$364–390**, **≈ $420–460 with reserve** |
| For comparison | | | Higgsfield only: ≈ 16,100 credits ≈ **$540** (Ultra annual) to **≈ $750** (monthly) |
| Quality (expected, untested) | Draft level: small models only; no full-quality Wan; 720p upscaled | Good to very good on environments and transitions; faces and fast human action at risk | Best available: premium models where they win, open models elsewhere |
| Speed | Slow: about 66 of the 180 L40S-equivalent hours needed fit in the free quotas before 20 Jan (37%) | About 4–6 working days of GPU time, in parallel with editing | Fastest: hero shots in minutes, the rest in parallel |
| Hardware | None of ours; notebooks with session limits | One 48 GB L40S, plus an H100 for hero finals and LoRAs | As B, smaller; plus a Higgsfield subscription |
| Limits | Weekly caps, 12 h sessions, no persistent server, T4s lack fast fp8 | Character consistency needs work (sheets, LoRAs); we carry the QC burden | Two pipelines to manage; credits expire if unused |
| Feasible for 15 premium videos by late January? | **No.** Feasible for the 90 s master and its cuts at draft quality | **Yes, if the bake-off passes on faces and motion** | **Yes** |
| Builds an independent studio? | Partly | **Yes** | **Yes**, with Higgsfield as an optional specialist |

## 9. Evaluation plan: open source against Higgsfield

1. **Six identical tests, each with the same locked keyframe(s), prompt intent and duration:**
   - S01 Ram's gold eye macro;
   - S03 carved Sarayu to water (first and last frame);
   - S04 monumental Ayodhya;
   - S12 Hanuman's leap (action);
   - S15 carved Ram to living silhouette (gold-to-life);
   - S18 living eyes (face fidelity).
2. **Contestants:** LTX-2.5, Wan 2.2 with the 4-step LoRA, and Wan 2.2 full quality, against Kling 4.0 and Seedance 2.5
   from Release 1.
3. **Blind scoring** by the QA director and the creative director on the existing rubric: face identity, anatomy,
   costume, cultural accuracy, photorealism, light, motion, camera and continuity. Score 1–5 each; reject automatically
   on any rejection criterion in the approval message.
4. **Record cost and wall time per accepted take**, not per attempt.
5. **Rule:** a model takes a shot category when it scores within 0.5 of the best at less than half the cost.
6. **Cost:**
   - open side about 8 GPU hours, **≈ $15–25**;
   - Higgsfield side ≈ 300–400 credits, already inside Release 1.
7. **Output:** results go on the dashboard's model-comparison view with accepted and rejected takes and reasons.

## 10. Integration with the existing pipeline (nothing replaced)

- `data/shots.json` stays the master manifest. Each shot's `method` gains an open-source route after the bake-off.
- Freefield apps are called with locked keyframes. Outputs land in `generated-video/` with prompt, model, seed, workflow
  hash, GPU, seconds and cost in the ledger, as the Higgsfield jobs would.
- `tools/check_comfy_workflows.py` checks workflows against any ComfyUI server before a paid GPU hour is spent.
- Blender renders the relief wall, the proscenium and depth passes for camera control. Remotion and FFmpeg do all
  typography, compositing, grade and delivery. Marathi stays in code (lint before render).

## 11. What was tested in this container (4 Dec)

| Test | Result |
|---|---|
| Freefield `npm run validate` | 120 apps (119 ready, 1 draft), 0 errors |
| Freefield test suite | 86/86 pass |
| ComfyUI 0.47.0 start (CPU) | Server up, 1,104 node types |
| Freefield workflows against our ComfyUI | 110/120 fully supported; all 8 we need supported |
| Wan FLF, Fun Camera, Uni3C, Phantom, VACE, LTX guide, Qwen edit, SeedVR2 nodes | Present |
| Blender 5.3 + MCP | Scene query answered over the MCP socket |
| PySceneDetect | Ran on our animatic |
| **Any actual generation** | **Not run: no GPU here. No claim of output quality is made** |

## 12. Needed from you

1. **Authorise the open-source bake-off:** up to **$25** on Vast.ai or RunPod (or use Modal's free $30 if you create a
   Modal account). It needs an account with prepaid credit and a Hugging Face read token, both entered by you on the
   provider's site, not in chat.
2. **Approve or edit the 15-video slate** in section 7, which drives every cost above.
3. **Keep Release 1 on hold** until the bake-off. The Higgsfield half of the comparison needs about 300–400 credits.
   The Ultra monthly offer expires on 8 Dec; missing it costs about $30 more per 3,000 credits later.

## Sources

Repositories inspected directly (cloned 4 Dec): Freefield `docs/lab-runs.md`, `docs/vram-map.md`, `docs/vram-measured.json`,
`apps/*/app.json` (model files and licences).

- GPU prices:
  - RunPod: [Thunder Compute](https://www.thundercompute.com/blog/runpod-pricing-vs-thunder-compute), [Northflank](https://northflank.com/blog/runpod-gpu-pricing), [computeprices](https://computeprices.com/providers/runpod)
  - Vast.ai: [markaicode](https://markaicode.com/pricing/vast-ai-pricing/), [gpueconomy](https://gpueconomy.com/providers/vast-ai), [gpucloudcost](https://gpucloudcost.com/vast-ai-pricing)
  - Modal: [modal.com/pricing](https://modal.com/pricing), [dupple](https://dupple.com/learn/modal-pricing)
- Free GPUs: [Modal free tiers](https://modal.com/resources/best-free-cloud-gpu-tiers), [Kaggle 2026](https://miniaitools.com/news/kaggle-guide-free-gpu-and-perks-2026/), [gpuperhour](https://gpuperhour.com/blog/free-cloud-gpus-and-credits), [Colab limits](https://freakyjolly.com/google-colab-free-gpu-limits/)
- Wan 2.2 speed: [RunPod guide](https://www.runpod.io/articles/guides/comfyui-wan-2-2), [Spheron](https://www.spheron.network/blog/image-to-video-gpu-cloud-ltx-wan-hunyuan/), [Lyceum](https://lyceum.technology/magazine/running-wan-2-2-on-cloud-gpu-vram/)
- Licences:
  - LTX-2: [LTX-2.3 LICENSE](https://huggingface.co/Lightricks/LTX-2.3/blob/main/LICENSE), [ltx.io](https://ltx.io/model/license)
  - FLUX: [VentureBeat on FLUX 3 Klein](https://venturebeat.com/technology/black-forest-labs-opens-flux-3-image-klein-weights-with-free-commercial-use-limited-to-smaller-businesses), [BFL help](https://help.bfl.ai/articles/9272590838-self-serve-dev-license-overview-pricing)
  - Remotion: [Remotion licence FAQ](https://www.remotion.dev/docs/license/faq)
