"""Generate 03_STORYBOARD_SPEC.md and 10_POC_BUDGET.md from the data files. Usage: python3 -I tools/make_docs.py"""
import json, subprocess, sys, pathlib
r = pathlib.Path(__file__).resolve().parent.parent
m = json.load(open(r / "data/shots.checked.json", encoding="utf-8"))
def tc(x): return f"{int(x//60)}:{x%60:04.1f}"
vo = {v["id"]: v for v in m["voiceover"]}
L = ["# 03 — Shot-by-shot storyboard specification", "", f"Generated from `data/shots.json` ({m['version']}). Validated by `tools/validate_timeline.py`: "
     f"{len(m['shots'])} shots, {m['length_s']} s, 9:16, {m['fps']} fps. Text safe zone: nothing in the top {m['safe_zone_px']['top']} px "
     f"or bottom {m['safe_zone_px']['bottom']} px of 1080×1920.", ""]
seq = None
for s in m["shots"]:
    if s["sequence"] != seq:
        seq = s["sequence"]; L += [f"## {seq}", ""]
    tag = " — **RELIEF-TO-LIFE**" if s["relief_to_life"] else ""
    L += [f"### {s['id']} · {tc(s['start'])}–{tc(s['end'])} ({s['end']-s['start']:.1f} s){tag}", "",
          f"- **Picture:** {s['picture']}", f"- **Purpose:** {s['purpose']}", f"- **Contrast:** {s['contrast']}",
          f"- **Camera:** {s['camera']} · **Light:** {s['light']}", f"- **Transition in:** {s['transition_in']}",
          f"- **Sound / VO:** {s['audio']}", f"- **Method:** {s['method']}" + (f" · **Test:** {', '.join(s['tests'])}" if s['tests'] else ""),
          *( [f"- **Proof-of-concept route:** {s['poc']}"] if s.get('poc') else [] ), ""]
L += ["## Narration (final recommended)", "", "| ID | Starts | Slot | Est. | Line |", "| --- | --- | --- | --- | --- |"]
L += [f"| {v['id']} | {tc(v['start'])} | {v['slot_s']} s | {v['_est']} s | {v['text']} |" for v in m["voiceover"]]
L += ["", "## On-screen text", "", "| ID | On | Off | Needs | Text | Note |", "| --- | --- | --- | --- | --- | --- |"]
L += [f"| {c['id']} | {tc(c['start'])} | {tc(c['end'])} | {c['_need']} s | {c['text']} | {c['kind']} |" for c in m["cards"]]
L += ["", "## Audio cue map", "", "| Time | Cue |", "| --- | --- |"] + [f"| {tc(a['t'])} | {a['cue']} |" for a in m["audio_cues"]]
(r / "03_STORYBOARD_SPEC.md").write_text("\n".join(L) + "\n", encoding="utf-8")
md = subprocess.run([sys.executable, "-I", str(r / "tools/budget.py"), str(r / "data/budget.json"), "--md"], capture_output=True, text=True).stdout
b = json.load(open(r / "data/budget.json", encoding="utf-8"))
head = f"""# 10 — Proof-of-concept credit budget (corrected)

Generated from `data/budget.json` by `tools/budget.py`. Unit costs are free Higgsfield quotes taken on
4 Dec 2026; every batch is quoted again immediately before it runs, and actual cost is logged.

**The Gate 1 error, reconciled.** Batch A4 listed 44 images at 2–4 credits but allocated 48 credits; 44
individual images would cost 88–176. In this plan one billed job is one image (a quote for 4 variants
cost 8 = 4 × 2), and a character turnaround is one image holding four views, so "views" and "jobs" are
no longer mixed: every row below counts billed jobs.

**Balance today:** {b['account']['balance_credits']} credits ({b['account']['plan']} plan). **Nothing is bought or generated without your explicit yes.**
Credit packs offered: {', '.join(map(str, b['credit_packs_offered']))} credits; pack prices were not retrieved (doing so opens checkout links).

**Seedance assumption:** Seedance 2.5 runs as two 480p drafts (18 each), and the better one is finalised
at 1080p. The finalising price cannot be quoted until a draft exists; it is budgeted at the full 1080p
price (96) to be safe.

"""
(r / "10_POC_BUDGET.md").write_text(head + md.replace("\nBilled", "\n```\nBilled", 1) + "```\n", encoding="utf-8")
print("ok")
# 02 screenplay and 11 reviewer package
sc = json.load(open(r / "data/script.json", encoding="utf-8")); fin = {f["id"]: f for f in sc["final"]}
P = ["# 02 — Revised 90-second screenplay (Gate 1b)", "", "Vertical 9:16. Narration: male baritone, close to the microphone. Lines are the final recommended set,",
     "pending the human Marathi reviewer (11_MARATHI_REVIEWER_PACKAGE). Timings come from the validated manifest.", ""]
seq = None
for s in m["shots"]:
    if s["sequence"] != seq:
        seq = s["sequence"]; first = [x for x in m["shots"] if x["sequence"] == seq]
        P += [f"## {seq.upper()} — {tc(first[0]['start'])}–{tc(first[-1]['end'])}", ""]
    P += [f"{s['picture']}", ""]
    for v in m["voiceover"]:
        if s["start"] <= v["start"] < s["end"]:
            f = fin[v["id"]]
            P += [f"> **NARRATOR** ({f['delivery']}) — {tc(v['start'])}", f"> **{f['text']}**", f"> *{f['pron']}* — {f['meaning']}", ""]
    for c in m["cards"]:
        if s["start"] <= c["start"] < s["end"]:
            P += [f"**ON SCREEN ({tc(c['start'])}–{tc(c['end'])}):** {c['text']} — {c['kind']}", ""]
P += ["**CUT TO BLACK.**", ""]
(r / "02_SCREENPLAY_90S.md").write_text("\n".join(P), encoding="utf-8")
K = ["# 11 — Human Marathi reviewer package", "",
     "For a native Marathi editor (literary and spoken register). Please mark each line **approve / change / reject** and",
     "write any correction in Devanagari. Automated check: `lint_marathi.py` reports 0 errors (one intended halant in the",
     "Sanskrit verse). The pronunciation guide is IAST-based, ṃ for every anusvara; the voice artist reads the Devanagari.", "",
     "## A. Final recommended narration", "", "| ID | At | Marathi | Pronunciation | Meaning | Delivery | Approve / change |", "| --- | --- | --- | --- | --- | --- | --- |"]
K += [f"| {f['id']} | {tc(f['start'])} | {f['text']} | {f['pron']} | {f['meaning']} | {f['delivery']} | |" for f in sc["final"]]
K += ["", "## B. Alternatives kept", "", "| ID | Marathi | Why it exists | Prefer? |", "| --- | --- | --- | --- |"]
K += [f"| {a['id']} | {a['text']} | {a['note']} | |" for a in sc["alternatives"]]
K += ["", "## C. What changed from the producer's director's cut, and why", "", "| Change | Reason |", "| --- | --- |"]
K += [f"| {a} | {b} |" for a, b in sc["changes"]]
K += ["", "## D. Questions for the reviewer", "",
      "1. F3–F6 spread one genitive chain (…एका युगाची… त्यागाची… निष्ठेची… आणि मर्यादेची) over 15 s of picture. Does it still read as one saga?",
      "2. F2 \"जागी होते\" vs \"आजही जिवंत आहे\": which is more natural for a saga awakening?",
      "3. F9 \"उभा ठाकला\" vs \"उभा राहिला\".",
      "4. F11 \"ती गाथा… आता रंगमंचावर.\" — is the verbless line acceptable, or use \"…अवतरते\"?",
      "5. Written forms (मावळले, लोटली) vs spoken forms for a trailer voice.",
      "6. The verse F8 keeps the visarga (dharmaḥ); please confirm the Sanskrit pronunciation guidance.", "",
      "## E. Earlier versions (for reference)", "", "**Original Script A**", ""]
K += [f"- {x['id']}: {x['text']}" for x in sc["versions"]["original_script_a"]]
K += ["", "**Producer's director's cut**", ""] + [f"- {x['time']} {x['text']}" for x in sc["versions"]["directors_cut"]]
K += ["", "**Marathi language director's Version 3**", ""] + [f"- {x.get('id')}: {x['text']}" for x in sc["versions"]["marathi_director_v3"]]
K += ["", "## Sign-off", "", "| Reviewer | Date | Decision |", "| --- | --- | --- |", "| | | |"]
(r / "11_MARATHI_REVIEWER_PACKAGE.md").write_text("\n".join(K) + "\n", encoding="utf-8")
print("ok 02 11")
