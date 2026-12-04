# Pre-production package — Gate 1b (4 Dec 2026)

Phone dashboard (private artifact, generated from these files): https://claude.ai/artifact/Si8rqaLdrxnAhsx3LKZuto

| # | Document | Source of truth |
| --- | --- | --- |
| 1 | `01_TREATMENT.md` — final recommended treatment | written |
| 2 | `02_SCREENPLAY_90S.md` — revised 90 s screenplay | generated from `data/shots.json` + `data/script.json` |
| 3 | `03_STORYBOARD_SPEC.md` — shot-by-shot specification (26 shots) | generated from `data/shots.json` |
| 4 | `04_ANIMATIC_15S_PLAN.md` — first-15 s animatic plan; v0 renders in `../renders/animatic/` | written |
| 5 | `05_CHARACTER_DESIGN.md` — characters, costume states with citations, continuity | written from the cultural review |
| 6 | `06_ENVIRONMENT_DESIGN.md` | written |
| 7 | `07_VFX_TRANSITION_BIBLE.md` | written |
| 8 | `08_MUSIC_SOUND_BRIEF.md` — score, cue sheet, VO direction, mix, rights register | sound director |
| 9 | `09_MODEL_TEST_METHOD.md` | written |
| 10 | `10_POC_BUDGET.md` — corrected credit budget | generated from `data/budget.json` |
| 11 | `11_MARATHI_REVIEWER_PACKAGE.md` | generated from `data/script.json` |
| 12 | `12_APPROVAL_CHECKLIST.md` | written |
| 13 | `13_MISSING_ASSETS.md` | written |
| 14 | `14_SCHEDULE_DEPENDENCIES.md` | written |

Reviews behind it: `../creative/reviews/ECD_GATE1B.md`, `../quality-control/cultural-review/GATE1B_REVIEW.md`,
`../quality-control/marathi-review/SCRIPT_A_REVIEW.md`.

## Rebuild and check (no network, no credits)
```bash
cd teaser/preproduction
python3 -I tools/validate_timeline.py data/shots.json data/budget.json   # timeline, VO fit, card reading time
python3 -I tools/budget.py data/budget.json                              # budget arithmetic, releases, reserve
python3 -I ../typography/tools/lint_marathi.py data/script_final.mr.json  # Marathi QA
python3 -I tools/make_docs.py && python3 -I tools/build_dashboard.py     # regenerate docs and dashboard
cp data/shots.checked.json ../editing/remotion/src/data/shots.json
cd ../editing/remotion && npx remotion render Animatic15 ../../renders/animatic/animatic_v0_first15s_1080x1920.mp4 --browser-executable=/opt/pw-browsers/chromium
```
