# API_INTEGRATIONS.md — 4 Dec 2026

How every tool is reached from this repository. No secret is ever written to a file in git.

## Status

| Service | Purpose | How reached | Status today | What is needed |
| --- | --- | --- | --- | --- |
| **Higgsfield** | Images (Nano Banana Pro / 2.1, Kling Image 4.0, Seedream, FLUX 3.1, GPT Image 2.6), video (Kling 4.0 / 3.0 Omni, Seedance 2.5, Veo 3.1, Gemini Omni 1.2, Wan 3.0), upscale (Topaz, ByteDance), FPS boost, relight, video edit | MCP connector in Claude (connected) | **Connected. Lite plan, 8.03 credits** — not enough for one Kling 4.0 shot (30) | A credit top-up or plan upgrade, approved by you (Decision G6) |
| Gemini API / Vertex AI | Direct fallback for Nano Banana, Omni, Veo 3.1 (Vertex) | REST, key via `request_credential` (proxy-injected) | Not connected | Only if Higgsfield fails a need |
| Runway API | Fallback hub (Kling 4.0, Seedance 2.5, Gen-4.5, Aleph, Magnific upscale) | REST, key via `request_credential` | Not connected | Optional |
| Kling official API | Kling 3.0 Omni Elements direct | REST + JWT | Not connected | Optional |
| **ElevenLabs** | Marathi TTS (v3/v4), Music v2.5, SFX | REST, key via `request_credential` (header `xi-api-key`) | Not connected | API key on a Starter+ plan (commercial use) |
| Sarvam AI | Marathi TTS audition (Bulbul v4) | REST, key via `request_credential` (header `api-subscription-key`) | Not connected | Optional API key |
| Marathi speech-to-text | Transcribe testimonials rv01/rv05/rv07/rv08 | Sarvam Saarika or ElevenLabs Scribe | Not connected | Same keys as above; local Whisper failed |
| Remotion 4 | Edit, titles, all versions | Local, `teaser/editing/remotion` | Installed | Nothing (Free License, non-profit) |
| FFmpeg 6, ImageMagick | Conform, contact sheets, loudness | Local | Installed | Nothing |
| Chromium + Playwright | Marathi proofs, frame inspection | Local | Installed | Nothing |
| Fonts | Tiro Devanagari Marathi, Noto Serif Devanagari, Mukta, Noto Sans Devanagari | `teaser/typography/fonts` (OFL) | Installed | Nothing |
| Google Drive | Masters and large media (GitHub is unsuitable for GB-scale video) | MCP connector (small-business plugin) | Available | Your OK on the folder (Decision G9) |
| Git LFS | Mid-size media in the repo | git-lfs 3.4.1 installed | Not yet enabled | GitHub LFS quota is small; prefer Drive for masters |

## Manual workflows (no usable API from this container)

| Tool | Why manual | Hand-off |
| --- | --- | --- |
| Topaz Video (desktop) | Desktop app | We export ProRes/PNG sequences to Drive; operator upscales; returns to `generated-video/upscaled/` with the same names |
| DaVinci Resolve (grade) | Desktop app; scripting needs Studio | We hand an XML/EDL + media; colourist returns a graded ProRes 4444 master |
| Midjourney (optional look development) | No official API | Operator runs prompts from `storyboard/prompts/`; saves into `generated-images/manual/` with prompt and job ID |
| Human Marathi voice artist | A person | Script from `VOICEOVER_MARATHI.md`, guide track from TTS; 48 kHz/24-bit WAV per line |
| Live shehnai, dhol, shankh, bells | Musicians | Cue sheet and click from `SOUND_DESIGN.md`; stems 48 kHz/24-bit |

## Rules for paid jobs

1. Quote first with `estimate_video_cost` / `estimate_image_cost` (free).
2. Present the batch (shots, model, credits, ≈ USD) and get your yes.
3. Submit; record job ID, model, prompt file, references, seed and credits in `generated-*/manifest.json`.
4. Download outputs into the repo layout; QC before any further spend on that shot.
