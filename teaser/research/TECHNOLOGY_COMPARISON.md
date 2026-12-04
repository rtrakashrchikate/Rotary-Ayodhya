# Technology comparison — 4 Dec 2026

The research subagent checked every figure on an official page unless it is marked *(unverified)*.
Higgsfield credit quotes come from its connected MCP (`estimate_video_cost`, free, no job submitted).

## What changed in 2026 (affects the plan)

- **OpenAI Sora API shut down 24 Sep 2026**, no replacement ([deprecations](https://developers.openai.com/api/docs/deprecations)). OpenAI is out for video.
- **Veo 3.1 previews left the Gemini API on 22 Oct 2026**; Veo 3.1 remains on Vertex AI and on Higgsfield. Google now steers developers to **Gemini Omni Flash 1.2** (renders 720p natively; 1080p/4K are upsampled).
- **Kling 4.0** (Oct 2026) and **Seedance 2.5** (Aug 2026) are the new top tier.
- **Udio** has disabled downloads (UMG deal). Out.

## A. Video generation

| Model | Strengths for this film | Limits | Access | Price (8 s, 1080p) | Links |
| --- | --- | --- | --- | --- | --- |
| **Kling 4.0** | Up to 15 references (10 images, 5 videos, 7 subjects), 10 keyframes, 3–30 s, 4K and 21:9, multi-shot, camera moves copied from a reference video | Official Kling API for 4.0 *(unverified)* | Higgsfield MCP (connected), Runway API | Higgsfield **30 credits**; Runway $1.88 | [Kling 4.0](https://kling.ai/blog/kling-4-ai-video-model) |
| **Kling 3.0 Omni** | "Elements" identity locking, first + last frame, multi-shot, 4K mode | 15 s max | Official Kling API, Higgsfield | Official $1.12 (Pro, with audio) | [kling llms.txt](https://kling.ai/llms.txt) |
| **Seedance 2.5** | 4–30 s, up to 50 mixed references (image, video, audio), first + last frame in omni mode, native 4K, video extension and edit; #2 image-to-video on Artificial Analysis | Most expensive; BytePlus not offered in all regions | Higgsfield MCP, Runway API, BytePlus | Higgsfield **128 credits** (4K: 224); Runway $5.44 | [BytePlus](https://byteplus.com/en/blog/dreamina-seedance2-5) |
| **Veo 3.1** | Photoreal light and texture, native audio | 4/6/8 s only; on Higgsfield start frame only (no end frame) | Vertex AI, Higgsfield | Higgsfield **80 credits** (preview, high); Vertex $1.60 video only | [Vertex pricing](https://cloud.google.com/vertex-ai/generative-ai/pricing) |
| **Gemini Omni Flash 1.2** | 7 image references, first + last frame, extend in 10 s steps, conversational edits | 720p native; upsampled above | Gemini API, Vertex, Higgsfield | Higgsfield **26 credits** | [Google blog](https://blog.google/innovation-and-ai/technology/developers-tools/build-with-gemini-omni-1-1-flash/) |
| Wan 3.0 / Prime | 10 image references, first + last frame, audio-reference, 2–30 s | 1080p max; open weights stop at Wan 2.2 | Higgsfield, Runway | Runway $1.60 | [Runway pricing](https://docs.dev.runwayml.com/guides/pricing/) |
| Runway Gen-4.5 / Aleph 2 | One API resells ~25 models; Aleph edits existing footage | Gen-4.5 resolution *(unverified)* | Runway API | $0.96 | [Runway pricing](https://docs.dev.runwayml.com/guides/pricing/) |
| MiniMax H3 | Strong text-to-video, keyframes | 768p or 2K | Higgsfield, Runway | Runway $1.20 (2K) | [AA board](https://artificialanalysis.ai/video/leaderboard/text-to-video) |
| MAGI-2, FLUX 3 Video, Grok 1.5, Luma Ray 3.2 | MAGI-2 currently #1 image-to-video on AA; Luma outputs HDR/EXR | Less proven for identity | Mostly Higgsfield / own APIs | FLUX 3 $1.92 | [AA image-to-video](https://artificialanalysis.ai/video/leaderboard/image-to-video) |
| OpenAI Sora 2 | — | **API shut down** | none | — | — |

Higgsfield credits cost about **$0.015 (Ultra, annual) to $0.049 (Plus, monthly)** each
([pricing.md](https://higgsfield.ai/pricing.md)), so Kling 4.0 ≈ $0.45–1.47 and Seedance 2.5 ≈
$1.92–6.27 per 8 s shot. The account today holds **8.03 credits on the Lite plan**: not enough for one shot.

**Deity depiction:** none of the published policies singles out religious figures; each vendor runs
its own filters. Every chosen model gets a reverent test prompt for Ram, Sita, Lakshman and Hanuman
before we commit (Phase 2 test, small spend, needs approval).

## B. Reference sheets (characters, environments, keyframes)

| Model | Why | Price | Link |
| --- | --- | --- | --- |
| **Nano Banana 2.1 / Pro (Gemini image)** | 14 references, holds up to 4 characters consistent, 4K | $0.05 (2K) – $0.24 (4K Pro) | [pricing](https://aistudio.google.com/docs/pricing) |
| FLUX 3.1 Image | Second opinion; ~16 MP | $0.03–0.28 | [BFL](https://bfl.ai/pricing) |
| GPT Image 2.6 | Strong prompt fidelity | token-priced | [model page](https://developers.openai.com/api/docs/models/gpt-image-2.6-sunburst) |
| Seedream 5.5, Ideogram 4.6 | Alternates | $0.02–0.20 | [Runway](https://docs.dev.runwayml.com/guides/pricing/), [Ideogram](https://ideogram.ai/features/api-pricing) |
| Midjourney V8.1 | Beautiful painterly looks | **no official API** → manual workflow only | — |

## C. 4K finishing

| Route | Price | Note |
| --- | --- | --- |
| Native 4K generation (Kling 4K, Seedance 4K, Veo 4K) | about 2× the 1080p price | Best detail; only for hero shots |
| Topaz Video (desktop) / Astra 2 | $59/month | Commercial use allowed under $1M revenue ([pricing](https://www.topazlabs.com/pricing)). Desktop only → manual step on a user machine |
| Topaz / ByteDance upscale on Higgsfield | credits | Automatable through the MCP |
| Magnific via Runway | ≈ $26 for 90 s | Creative upscale, can hallucinate detail |
| DaVinci Resolve Studio Super Scale | $295 once | Also 10-bit grade |

## D. Marathi voice

| Tool | Verdict | Price | Link |
| --- | --- | --- | --- |
| **ElevenLabs v3 / v4** | Marathi (`mr`) supported; most expressive; audio tags for dramatic delivery | $0.08 / 1K chars | [models](https://elevenlabs.io/docs/overview/models) |
| **Sarvam Bulbul v4** | Native Indian prosody, 200+ voices, mr-IN | ₹20 / 10K chars | [docs](https://docs.sarvam.ai/api-reference-docs/text-to-speech/convert) |
| Gemini 3.8 Flash TTS | Marathi, style prompts | token-priced | [docs](https://aistudio.google.com/docs/speech-generation) |
| Google Chirp3-HD mr-IN | ~30 voices, good | *(unverified)* | [voices](https://docs.cloud.google.com/text-to-speech/docs/list-voices-and-types) |
| Azure mr-IN | Newsreader tone | — | [languages](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support?tabs=tts) |
| AI4Bharat Indic Parler-TTS | Open, free, modest quality | free | [model card](https://huggingface.co/ai4bharat/indic-parler-tts) |
| **Professional Marathi voice artist** | The benchmark for a theatrical trailer voice | studio fee | manual workflow |

## E. Music and sound

| Tool | Verdict | Price | Link |
| --- | --- | --- | --- |
| **ElevenLabs Music v2.5** | API, composition plans, section edits, clear commercial terms | $0.15/min | [docs](https://elevenlabs.io/docs/overview/capabilities/music) |
| **ElevenLabs SFX** | Conch, bells, crowd, impacts | $0.12/min | [pricing](https://elevenlabs.io/pricing/api) |
| Google Lyria 3.5 | Full songs, SynthID watermark, no stems | $0.08/song | [docs](https://aistudio.google.com/docs/music-generation) |
| Suno v6 | Stems on paid plans; no official API; rights litigated | $8–100/month | [pricing](https://suno.com/pricing) |
| Stable Audio 3.0 | Licensed training data, Enterprise indemnity | — | [product](https://stability.ai/stable-audio) |
| Udio | Downloads disabled | — | — |
| **Human composer / live shehnai, dhol, shankh recordings** | Authentic Indian instrumentation that no vendor confirms it can generate | fee | manual workflow |

## F. Assembly and finishing

| Tool | Role | Licence |
| --- | --- | --- |
| **Remotion 4** | The edit as code: all versions, all Marathi text, re-renderable | Free for non-profits regardless of size ([FAQ](https://www.remotion.dev/docs/license/faq)) |
| **FFmpeg** | Conform, contact sheets, loudness, encodes | LGPL/GPL |
| DaVinci Resolve 21 (free / Studio) | Final colour grade and 10-bit master | free / $295 |
| After Effects + nexrender | Not needed: Remotion covers titles and compositing | — |

## Recommendation per task

| Task | Pick | Why | Fallback |
| --- | --- | --- | --- |
| Generation hub | **Higgsfield MCP** (already connected) | One account reaches Kling 4.0, Seedance 2.5, Veo 3.1, Gemini Omni, Wan 3.0, Topaz; jobs can be quoted, submitted and tracked from this session | Runway API key (same models, USD billing) |
| Character + environment sheets | **Nano Banana Pro / 2.1** | Best multi-character consistency, 4K | FLUX 3.1 |
| Character shots | **Kling 4.0** with sheet references and first/last keyframes | Strongest identity control at the lowest price | Kling 3.0 Omni Elements |
| Hero spectacle shots (temple reveal, celestial, army) | **Seedance 2.5** (1080p, selective 4K) | Highest motion and image quality, 30 s takes, extension | Veo 3.1 |
| Landscapes | **Veo 3.1** | Photoreal light | Seedance 2.5 |
| Upscale to 4K | Native 4K for 3–5 hero shots; **Topaz** for the rest | Real detail where it shows; cost elsewhere | ByteDance upscale |
| Marathi narration | **Human voice artist** for the master; ElevenLabs v3 and Sarvam Bulbul for the temp track and auditions | A trailer voice carries the film | ElevenLabs v3 alone |
| Score | **ElevenLabs Music v2.5** for the temp score and stems; live shehnai, dhol and shankh overdubs recommended | Licensing clear; real instruments sell authenticity | ElevenLabs only |
| SFX | ElevenLabs SFX + recorded temple bells | — | — |
| Edit, titles, versions | **Remotion + FFmpeg** | Text is code, every version re-renders | — |
| Grade | DaVinci Resolve (free) on a user machine | 10-bit control | Remotion LUT pass |

## Rough cost (15 shots, about 3 takes each)

| Item | Higgsfield credits | ≈ USD |
| --- | --- | --- |
| 10 character shots × 3 takes, Kling 4.0, 8 s | 900 | $14–44 |
| 5 hero shots × 3 takes, Seedance 2.5, 8 s, 1080p | 1,920 | $29–94 |
| 3 hero shots re-done at native 4K, Seedance 2.5 | 672 | $10–33 |
| Reference sheets and keyframes, ~100 images | ~300 *(estimate)* | ~$10 |
| Upscale remaining shots to 4K | *(quote at the time)* | $20–60 |
| **Generation subtotal** | **≈ 3,800** | **≈ $85–240** |
| Marathi voice (AI temp) / human artist | — | $5 / studio fee |
| Music + SFX (AI) / live overdubs | — | $10 / musician fees |

Plus 30 % contingency for regenerating weak shots. The exact spend is quoted per batch before submission.
