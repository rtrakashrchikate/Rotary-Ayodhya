# 10 — Proof-of-concept credit budget (corrected)

Generated from `data/budget.json` by `tools/budget.py`. Unit costs are free Higgsfield quotes taken on
4 Dec 2026; every batch is quoted again immediately before it runs, and actual cost is logged.

**The Gate 1 error, reconciled.** Batch A4 listed 44 images at 2–4 credits but allocated 48 credits; 44
individual images would cost 88–176. In this plan one billed job is one image (a quote for 4 variants
cost 8 = 4 × 2), and a character turnaround is one image holding four views, so "views" and "jobs" are
no longer mixed: every row below counts billed jobs.

**Balance today:** 8.03 credits (lite plan). **Nothing is bought or generated without your explicit yes.**
Credit packs offered: 500, 1000, 2000, 4000 credits; pack prices were not retrieved (doing so opens checkout links).

**Seedance assumption:** Seedance 2.5 runs as two 480p drafts (18 each), and the better one is finalised
at 1080p. The finalising price cannot be quoted until a draft exists; it is budgeted at the full 1080p
price (96) to be safe.

| Batch | Stage | What | Unit | Jobs | Credits each | Total |
| --- | --- | --- | --- | --- | --- | --- |
| A1 | A images | Style frames | nano_banana_pro 2K, 9:16, 1 image | 6 | 2 | 12 |
| A2 | A images | Cross-model gold check | Seedream 5.5 2K, 1 image | 2 | 1.5 | 3 |
| A2b | A images | Cross-model gold check | Kling Image 4.0 2K, 1 image | 2 | 2 | 4 |
| A3 | A images | Relief material and panels | nano_banana_pro 2K, 9:16, 1 image | 8 | 2 | 16 |
| A4a-R | A images | Ram turnaround | nano_banana_pro 2K, 9:16, 1 image | 3 | 2 | 6 |
| A4a | A images | Character turnarounds | nano_banana_pro 2K, 9:16, 1 image | 9 | 2 | 18 |
| A4b-R | A images | Ram costume states | nano_banana_pro 2K, 9:16, 1 image | 4 | 2 | 8 |
| A4b | A images | Costume-state detail sheets | nano_banana_pro 2K, 9:16, 1 image | 10 | 2 | 20 |
| A4c-R | A images | Ram locked sheets | nano_banana_pro 4K, 9:16, 1 image | 2 | 4 | 8 |
| A4c | A images | Locked character sheets | nano_banana_pro 4K, 9:16, 1 image | 5 | 4 | 20 |
| A4d | A images | Vanara army and Ravana silhouette concepts | nano_banana_pro 2K, 9:16, 1 image | 4 | 2 | 8 |
| A5a | A images | Environment views | nano_banana_pro 2K, 9:16, 1 image | 12 | 2 | 24 |
| A5b | A images | Locked environment sheets | nano_banana_pro 4K, 9:16, 1 image | 6 | 4 | 24 |
| T5k | B tests | Carved Ram drawing the bow becomes the living silhouette (beat 10, relief-to-life #2): identity, pose, anatomy | nano_banana_pro 2K, 9:16, 1 image | 4 | 2 | 8 |
| T5l | B tests | T5 keyframe locks | nano_banana_pro 4K, 9:16, 1 image | 2 | 4 | 8 |
| T5v | B tests | T5 Kling takes | kling4_0 image-to-video, 1080p, 6 s, 9:16 | 3 | 22.5 | 67.5 |
| T5d | B tests | T5 Seedance drafts | seedance_2_5 omni_reference, 480p draft, 6 s, no audio | 2 | 18 | 36 |
| T5f | B tests | T5 Seedance finalise best draft | seedance_2_5 omni_reference, 1080p, 6 s, no audio (also assumed for finalising a draft; the finalise price cannot be quoted until a draft exists) | 1 | 96 | 96 |
| T1k | B tests | Carved Sarayu becomes water; camera dips through (beat 3, relief-to-life #1) | nano_banana_pro 2K, 9:16, 1 image | 4 | 2 | 8 |
| T1l | B tests | T1 keyframe locks | nano_banana_pro 4K, 9:16, 1 image | 2 | 4 | 8 |
| T1v | B tests | T1 Kling takes | kling4_0 image-to-video, 1080p, 6 s, 9:16 | 3 | 22.5 | 67.5 |
| T1d | B tests | T1 Seedance drafts | seedance_2_5 omni_reference, 480p draft, 6 s, no audio | 2 | 18 | 36 |
| T1f | B tests | T1 Seedance finalise best draft | seedance_2_5 omni_reference, 1080p, 6 s, no audio (also assumed for finalising a draft; the finalise price cannot be quoted until a draft exists) | 1 | 96 | 96 |
| T7k | B tests | Opening hook: carved-eye macro with travelling flame reflection, pull-back to the wall (beats 1–2) | nano_banana_pro 4K, 9:16, 1 image | 3 | 4 | 12 |
| T7l | B tests | T7 local version: animated flame reflection over the 4K still (Remotion) | Remotion / FFmpeg (local) no generation | 1 | 0 | 0 |
| T7v | B tests | T7 generated eye macro (compare with local) | kling4_0 image-to-video, 1080p, 4 s, 9:16 | 2 | 15 | 30 |
| T7w | B tests | T7 wall-scale crane | kling4_0 image-to-video, 1080p, 6 s, 9:16 | 2 | 22.5 | 45 |
| T6k | B tests | Gold frame becomes the theatre proscenium (beat 15, relief-to-life #3, reversed) | nano_banana_pro 2K, 9:16, 1 image | 2 | 2 | 4 |
| T6l | B tests | T6 keyframe locks | nano_banana_pro 4K, 9:16, 1 image | 2 | 4 | 8 |
| T6c | B tests | T6 local 2.5D pull-back composite (Remotion) | Remotion / FFmpeg (local) no generation | 1 | 0 | 0 |
| T6v | B tests | T6 Kling first+last frame takes | kling4_0 image-to-video, 1080p, 6 s, 9:16 | 2 | 22.5 | 45 |
| T2k | B tests | Ram restraint shots: hands laying the ornaments; the three walking out of the gate; the eyes in diya light (beats 5, 12) | nano_banana_pro 4K, 9:16, 1 image | 2 | 4 | 8 |
| T2v | B tests | T2 Kling takes | kling4_0 image-to-video, 1080p, 6 s, 9:16 | 2 | 22.5 | 45 |
| T3k | B tests | Ancient Ayodhya rising-crane reveal with the tiny figure (beat 4) | nano_banana_pro 4K, 9:16, 1 image | 1 | 4 | 4 |
| T3v | B tests | T3 Veo 3.1 | veo3_1 preview, high, 6 s, 9:16 | 1 | 60 | 60 |
| T3w | B tests | T3 Kling | kling4_0 image-to-video, 1080p, 6 s, 9:16 | 1 | 22.5 | 22.5 |
| T4k | B tests | Hanuman rising and the Vanara host on the ridge (beats 8–9) | nano_banana_pro 4K, 9:16, 1 image | 2 | 4 | 8 |
| T4v | B tests | T4 Kling: Hanuman rising; Vanara host on the setu | kling4_0 image-to-video, 1080p, 6 s, 9:16 | 2 | 22.5 | 45 |
| T8 | B tests | Title integration in Remotion (placeholder until vectors) | Remotion / FFmpeg (local) no generation | 1 | 0 | 0 |
| R1 | retake | Extra Kling takes on T5/T1 (release 1) | kling4_0 image-to-video, 1080p, 6 s, 9:16 | 2 | 22.5 | 45 |
| R1b | retake | Extra Kling takes on T6/T2 (release 2) | kling4_0 image-to-video, 1080p, 6 s, 9:16 | 2 | 22.5 | 45 |
| R2 | retake | Keyframe redo (release 1) | nano_banana_pro 4K, 9:16, 1 image | 3 | 4 | 12 |
| R2b | retake | Keyframe redo (release 2) | nano_banana_pro 4K, 9:16, 1 image | 3 | 4 | 12 |

```
Billed generation jobs (first pass): 121
A images: 171
B tests: 767.5
  test T5: 215.5
  test T1: 215.5
  test T7: 87
  test T6: 57
  test T2: 53
  test T3: 86.5
  test T4: 53
  test T8: 0
Planned first pass: 938.5
Retake allocation: 114
Subtotal: 1052.5
Reserve (30% of total): 451.1
Total budget: 1503.6 -> round up 1510
Balance: 8.03
Needed on top of balance: 1495.5
Smallest pack combination: (500, 1000) = 1500 credits

By release (each carries its own 30% reserve):
  Release 1: planned 601.5 + retakes 57 = 658.5; reserve 282.2; total 940.7
  Release 2: planned 337 + retakes 57 = 394; reserve 168.9; total 562.9
```
