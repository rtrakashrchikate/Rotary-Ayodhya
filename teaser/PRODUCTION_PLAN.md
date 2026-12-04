# PRODUCTION_PLAN.md — v1, 4 Dec 2026

**Goal:** the finest possible 90-second cinematic teaser for अयोध्या — महानाट्य, plus 30 s, 15 s and
9:16 versions. They must be ready for the press launch and ticket opening (the plan doc names
**11 December 2026**), or, if that is too soon for full quality, for the paid-ads push from
**1 January 2027**. See Decision G10.

## 1. Pipeline at a glance

```
EVENT_FACTS ─┐
Decisions ───┼─► Creative bible ─► Script (Marathi) ─► Storyboard + animatic (temp VO, temp score)
Research ────┘                                              │
                                                            ▼
Character + environment sheets (Nano Banana Pro) ─► LOCK ─► Keyframes per shot (first/last frame)
                                                            │
                                                            ▼
        Shot generation (Kling 4.0 / Seedance 2.5 / Veo 3.1 via Higgsfield) ─► QC ─► regenerate or pass
                                                            │
                         Voice (human artist; ElevenLabs/Sarvam temp) ─┤
                         Score + SFX (ElevenLabs Music/SFX + live)    ─┤
                                                            ▼
     Remotion edit (titles in code) ─► 4K upscale/native 4K ─► grade ─► mix ─► QC ─► masters + versions
```

## 2. Phases and gates

| # | Phase | Output | Gate (who signs) | Spend |
| --- | --- | --- | --- | --- |
| 0 | Audit (done) | EVENT_FACTS, inventory, research, agents, fonts, Marathi QA tools | — | none |
| 1 | Decisions | Your answers to §7 | You | none |
| 2 | Creative development | CREATIVE_BIBLE, treatment, Marathi script (3 options for the narration), beat map | ECD + cultural consultant, then **you** | none |
| 3 | Look development | VISUAL_BIBLE, CHARACTER_BIBLE: 4 character sheets (Ram, Sita, Lakshman, Hanuman) × front/¾/profile/back + costume and weapon close-ups; 5 environment sheets | **You** approve; sheets then locked | ≈ 150–300 credits |
| 4 | Model bake-off | The same 2 test shots on Kling 4.0, Seedance 2.5, Veo 3.1 → pick per shot type | ECD + QA | ≈ 500 credits |
| 5 | Storyboard and animatic | STORYBOARD, SHOT_LIST, keyframes, 90 s animatic with temp VO and score in Remotion | **You** approve the animatic | ≈ 200 credits |
| 6 | Shot production | 12–18 shots, about 3 takes each, QC per take | QA per shot; ECD per sequence | ≈ 2,500–3,500 credits |
| 7 | Sound | Final VO session, score, SFX, mix | ECD | voice/music fees |
| 8 | Finishing | 4K (native for heroes, upscale for the rest), grade, titles, mix | QA full pass | upscale credits |
| 9 | Versions and delivery | All deliverables in §5 | **You** | none |

## 3. Proposed shape of the 90 seconds (superseded by `preproduction/02_SCREENPLAY_90S.md` and `preproduction/data/shots.json`)

| Time | Beat | What the audience feels |
| --- | --- | --- |
| 0–8 s | **Darkness and a single diya.** A conch sounds. A flame takes the form of the sun mark. | Mystery, stillness |
| 8–22 s | **The world of the Ramayana:** Sarayu at dawn, ancient Ayodhya revealed from the clouds, the city gates | Awe, scale |
| 22–40 s | **Character reveals:** Ram's hand on the bow; Sita in the forest light; Lakshman on guard; Hanuman rising from a mountain ridge | Devotion, recognition |
| 40–55 s | **The dharma-yuddha:** storm, fire arrows, an army of light — intercut with the narration's question | Tension, power |
| 55–68 s | **"Two Deepotsavs, a journey of centuries":** the first Deepotsav (Ram's return) dissolves to diyas on the ghats of today's Ayodhya and the temple | Emotion, continuity |
| 68–78 s | **Title:** अयोध्या in gold, rising out of the sun mark; महानाट्य; भारतवर्षातील अलौकिक धर्मयुद्ध | Climax |
| 78–90 s | **Facts and hook:** पुणेकरांनो, सज्ज व्हा! — dates, venue, organiser, booking card; final conch, a single diya | Call to act |

Narration is Marathi, 6–8 short lines. All text is set in Remotion. The 55–68 s beat depends on
Decision G1.

## 4. Character and continuity method

1. Each character gets one locked sheet (Nano Banana Pro, 4K) and one "Element" (Kling identity lock).
2. Every shot that shows a character is generated from a keyframe that uses that sheet, with first and
   last frames where the model allows it.
3. The QA director compares every take with the sheet: face, age, build, hair and jata, tilak,
   ornaments, costume colours, bow and quiver, Hanuman's gada and form.
4. Any drift means regenerate. Sheets are never edited after lock without an ECD decision.

## 5. Deliverables and specs

| # | Deliverable | Spec |
| --- | --- | --- |
| 1 | 90 s master (**9:16 vertical**, decision D1) | 2160×3840 where shots hold 4K, else 1080×1920; 24 fps; ProRes 422 HQ + high-bitrate H.265; stereo 48 kHz/24-bit; -14 LUFS social, -24 LKFS archive |
| 2 | 4K master and clean master (no event information) | As above. Native 4K for hero shots, Topaz for the rest. If a shot cannot hold 4K it is flagged in QC rather than passed off |
| 3 | Instagram Reel | 1080×1920, 30 fps, H.264, -14 LUFS, safe zones for Reels UI; re-framed per shot, with separate vertical generations where cropping fails |
| 4 | 30 s version | 16:9 and 9:16 |
| 5 | 15 s teaser | 16:9 and 9:16, six-second hook first |
| 6 | Marathi VO master | Per line WAV + full stem |
| 7 | Music and SFX masters | Stems: score, percussion, choir, SFX, VO |
| 8 | Editable project | Remotion source + strings.mr.json + manifests |
| 9 | Documentation | All `.md` files, QC reports, cost ledger |
| 10 | Originals | Every generated asset with prompt, model, seed and job ID |

## 6. Budget (indicative)

| Line | Estimate |
| --- | --- |
| Higgsfield generation (≈ 3,800 credits incl. bake-off and 4K heroes) | ≈ $85–240, depending on plan |
| 30 % contingency for regenerations | ≈ $25–70 |
| Topaz Video, one month (if used) | $59 |
| ElevenLabs Starter/Creator plan (TTS, music, SFX) | ≈ $5–22 per month *(check at purchase)* |
| Professional Marathi voice artist | studio quote needed |
| Live instrument overdubs (optional) | musician quotes needed |

## 7. Schedule and decisions

Schedule and dependency map: `preproduction/14_SCHEDULE_DEPENDENCIES.md`. Test budget: `preproduction/10_POC_BUDGET.md`.

### Decisions for you

The prioritised list is in the chat reply of 4 Dec 2026 and is copied to `creative/DECISIONS.md`
once answered.
