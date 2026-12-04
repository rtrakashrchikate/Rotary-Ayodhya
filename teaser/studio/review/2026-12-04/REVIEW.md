# Open-source GPU benchmark, 4 Dec 2026: outputs, cost, verdicts

All generation ran on Modal (one L40S, 4 CPU cores and 32 GiB per GPU container), started from GitHub Actions,
using only Apache-2.0 models:
- Z-Image Turbo for stills;
- Qwen-Image-Edit 2509 with the Lightning LoRA for edits;
- Wan 2.2 I2V and first/last-frame A14B fp8, plus the Lightning 4-step LoRA, for motion.

Sound is synthesised in code. Marathi is set in Remotion with Tiro Devanagari Marathi.

## Spend (authorised: US$7 in total)

| Batch | Cases | GPU container time | Modal bill (GPU + CPU + memory + egress) |
| --- | --- | --- | --- |
| B0 smoke | 2 | 98 s | $0.13 |
| B1 keyframes and edits | 20 | 248 s | $0.21 |
| B2 motion and corrected stills | 12 | 1,507 s | $1.03 + egress |
| **Month to date (Modal summary)** | 34 | | **$1.59 metered, $0.00 billed** (free credit and egress allowance) |

- The project ledger records $1.47, because it charges its own estimate when that is higher than the bill.
- Storage is free: under the 1 TiB a month allowance.
- After every batch, Modal's app list showed every batch app stopped with 0 tasks.

## Measured generation times (L40S)

| Step | Settings | Time | Peak VRAM |
| --- | --- | --- | --- |
| Z-Image still | 768×1280, 8 steps | 2–3 s (15 s cold) | 12–14 GB |
| Qwen edit | ~800×1328, 4 steps | 6–30 s | 29 GB |
| Wan 2.2 i2v | 480×832, 4-step, 81 frames | 59 s | 38 GB |
| Wan 2.2 i2v | 720×1280, 4-step, 81 frames | 146–154 s | 41–42 GB |
| Wan 2.2 first/last frame | 544×960, 20 steps, CFG 4, 81 frames | 492–494 s | 41–42 GB |

Seeds and prompts for every case are in `bench/batches.py` and `bench/cases.b*.json`.

## Verdicts after inspection

| # | Test | Result |
| --- | --- | --- |
| 1 | Shri Ram character design | **Pass**: bark cloth, jata, bow and quiver are consistent across four seeds. The complexion reads medium-brown, not syama. "Blue-black" in the prompt gave literal blue skin. **Decision needed.** |
| 1 | Continuity | **Pass**: Qwen edits kept hair, costume and bow while moving him to a terrace and a riverbank. |
| 2 | Golden eye macro | **Pass**: the carved gold eye, and an edit that brings it to life. |
| 3 | Monumental relief wall | **Pass**: scale is clear from the diya, and the push-in is steady. |
| 4 | Gold to water (Sarayu) | **Still frames pass**; the motion runs in the next batch. |
| 5 | Ancient Ayodhya | **Fail twice**: modern buildings and flags keep appearing. Next: describe an ancient capital without the city's name, or build the city in Blender. |
| 6 | Gold sculpture to living Shri Ram | **Partial**: the edit is excellent, but in motion the change happens in about 0.25 s; the proof slows it. Next: a longer clip or a midpoint frame. |
| 7 | Living eyes | **Pass** for the gold-eye awakening. **Fail** for human eyes only: the full face keeps appearing, so crop at the edit stage. |
| 8 | Hanuman | **Partial**: the build and stance are good and not comic, but the gada keeps coming out as a hammer. Next: replace the weapon with a Qwen edit from a reference. Movement is not tested yet. |

Also: in the ridge clip, Shri Ram's profile turns into view after 2 s, so only the first 1.75 s is usable without showing his face.

## Proof

`ayodhya_proof_14s.mp4`: 1080×1920, 24 fps, 14 s, -14.2 LUFS.
- 0–2.75 s: push in on the relief wall.
- 2.5–5.75 s: the eye awakens.
- 5.5–9.25 s: the relief comes alive.
- 9–11.75 s: Shri Ram on the ridge.
- 11.5–14 s: title (अयोध्या, महानाट्य, पुण्यात लवकरच…).

The clips are upscaled from 544–720 px wide, so detail is softer than a final master would be.

Build it again with `bash teaser/studio/proof/assemble.sh <B2 results> <out>`.
