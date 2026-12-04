# Rotary Ayodhya Mahanatya

Rotary Club of Pune Deccan Gymkhana presents *Ayodhya, ek mahanatya* on 28 and 29 January 2027
at Ganesh Kala Krida Manch, Pune, as a ₹2.50 Cr CSR fundraiser (Breathing Hope, Gift of Life,
Rotary Happy School).

## Standing rule: keep the plan updated every time

The living Marketing and Ticketing Plan is a Claude Doc:
https://claude.ai/artifact/8wSUQ512FHvA8NRDqdhwsa

Every session that brings new material, numbers or decisions (posters, videos, decks, ticket
sales, sponsor confirmations, owners, dates) must:

1. Read the doc first (changes since the last revision only), so other people's edits win.
2. Update the affected sections in place.
3. Move the as-of date in the byline to today.
4. Add a row at the top of section 12, "Change log": date and what changed.

## Teaser production (branch `claude/ayodhya-teaser-production`)

The 90-second cinematic teaser lives in `teaser/`. Start every session there by reading, in order:
`teaser/README.md`, `teaser/EVENT_FACTS.md`, `teaser/PRODUCTION_PLAN.md`, then `teaser/creative/DECISIONS.md`.

- Facts come only from `teaser/EVENT_FACTS.md`. Never invent a date, venue, name, price or link.
- Specialist subagents are in `.claude/agents/`. The executive-creative-director is the one creative
  authority; specialists never edit the bible files.
- No paid generation job, purchase or subscription without the user's approval of the provider and cost.
  Quote first (Higgsfield `estimate_*_cost` is free).
- Marathi text is set in code with the fonts in `teaser/typography/fonts`, never drawn by a model.
  Run `python3 -I teaser/typography/tools/lint_marathi.py teaser/typography/strings.mr.json` before any render.
- Originals in `teaser/reference-*` and `teaser/source-documents` are read-only.
- Never commit API keys. The Remotion project is `teaser/editing/remotion` (`npm install` restores packages).
- When the teaser changes dates, owners or budget, also update the plan doc (rule above).
