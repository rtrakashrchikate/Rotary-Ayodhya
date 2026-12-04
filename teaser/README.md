# अयोध्या — 90-second cinematic teaser

Production repository for the cinematic teaser of the Marathi stage production **अयोध्या — महानाट्य**,
organised by the Rotary Club of Pune Deccan Gymkhana for its ₹2.50 Cr charitable fundraiser.

## Read first

| File | What it holds |
| --- | --- |
| `EVENT_FACTS.md` | Every fact the film may state, with its source. Nothing else is a fact. |
| `PRODUCTION_PLAN.md` | Phases, gates, deliverables, budget, decisions awaiting approval |
| `API_INTEGRATIONS.md` | Each tool, how it is reached (API, MCP or manual), credentials needed |
| `research/TECHNOLOGY_COMPARISON.md` | Sourced comparison of generation, voice, music and finishing tools |
| `studio/OPEN_SOURCE_STUDIO.md` | Open-source studio review (Freefield + ComfyUI), GPU costs, scenarios A/B/C, bake-off plan; tools in `studio/tools` |
| `studio/modal/README.md` | GPU benchmark runner on Modal: account setup, spending controls, commands (RunPod fallback in `studio/runpod`) |
| `studio/LICENCES.md` | Exact licence of every model checkpoint, and the questions before publishing FLUX or LTX output |
| `studio/bench/` | Benchmark cases (round 1: 37 cases over the 8 priority tests) and, after runs, their results |
| `documentation/ASSET_INVENTORY.md` | Every supplied file, what it shows, how it can be used |
| `creative/DECISIONS.md` | Dated creative decisions by the executive creative director |

Creative bibles (`CREATIVE_BIBLE.md`, `VISUAL_BIBLE.md`, `CHARACTER_BIBLE.md`, `STORYBOARD.md`,
`SHOT_LIST.md`, `VOICEOVER_MARATHI.md`, `SOUND_DESIGN.md`, `TYPOGRAPHY_GUIDE.md`) are written in
Phase 2, after the decisions in `PRODUCTION_PLAN.md` §7 are approved.

## Folders

```
teaser/
  research/            tool research and tests
  creative/            treatment, scripts, decisions log
  storyboard/          boards, animatic, per-shot prompts (storyboard/prompts/)
  characters/          character reference sheets (approved = locked)
  environments/        environment sheets and VFX notes
  reference-images/    supplied posters (read-only)
  reference-video/     supplied clips (read-only)
  source-documents/    supplied deck and concept note (read-only)
  generated-images/    keyframes and sheets + manifest.json
  generated-video/     generated shots + manifest.json
  voiceover/  music/  sound-effects/
  typography/          fonts (OFL), strings.mr.json, tools/ (lint + proof)
  motion-graphics/     title, particles, overlays
  editing/remotion/    the edit, as code (all versions)
  renders/             exports
  quality-control/     contact sheets, proofs, QC reports
  documentation/       inventory, delivery specs
```

## Tools you can run today

```bash
# Marathi text QA (glyph coverage, misspellings, Hindi substitutions)
python3 -I teaser/typography/tools/lint_marathi.py teaser/typography/strings.mr.json
# Visual proof of every string in all three fonts (Chromium shaping)
NODE_PATH=$(npm root -g) node teaser/typography/tools/proof.js teaser/typography/strings.mr.json teaser/quality-control/typography-proof.png
# The edit
cd teaser/editing/remotion && npm install && npm run dev
```

## Specialist team

Ten Claude Code subagents in `.claude/agents/`: executive-creative-director (sole creative authority),
screenwriter, cinematographer, mythology-cultural-consultant, vfx-supervisor,
marathi-typography-specialist, sound-designer-composer, film-editor, production-engineer, qa-director.

## Licences

Fonts: SIL Open Font License (see each `OFL.txt`). Remotion: Free License for non-profit
organisations (remotion.dev/docs/license/faq). Generated media: per the provider terms recorded in
`research/TECHNOLOGY_COMPARISON.md`.
