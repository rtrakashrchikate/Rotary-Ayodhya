"""Validate the 90 s shot manifest. Usage: python3 -I tools/validate_timeline.py data/shots.json [data/budget.json]
Checks: contiguous shots 0..length with no gap or overlap; unique ids; required fields; VO lines fit their
slot (estimated from Marathi syllables) and do not overlap; on-screen cards have reading time; motif count;
test ids exist in the budget; every shot in the opening has a proof-of-concept route."""
import json, re, sys
m = json.load(open(sys.argv[1], encoding="utf-8"))
budget = json.load(open(sys.argv[2], encoding="utf-8")) if len(sys.argv) > 2 else None
E, W = [], []
L = m["length_s"]; eps = 1e-6
shots = m["shots"]
REQ = ["id", "start", "end", "sequence", "picture", "purpose", "contrast", "camera", "light", "transition_in", "audio", "method"]
ids = set()
t = 0.0
for s in shots:
    for k in REQ:
        if k not in s or s[k] in ("", None): E.append(f"{s.get('id')}: missing {k}")
    if s["id"] in ids: E.append(f"duplicate id {s['id']}")
    ids.add(s["id"])
    if abs(s["start"] - t) > eps: E.append(f"{s['id']}: starts {s['start']} but previous ends {t} (gap/overlap)")
    if s["end"] <= s["start"]: E.append(f"{s['id']}: end before start")
    if s["end"] - s["start"] < 0.75: W.append(f"{s['id']}: very short shot {s['end']-s['start']:.2f}s")
    t = s["end"]
if abs(t - L) > eps: E.append(f"shots end at {t}, film length {L}")
motif = [s["id"] for s in shots if s.get("relief_to_life")]
if len(motif) > m.get("max_relief_to_life", 3): E.append(f"relief-to-life used {len(motif)} times: {motif}")

def syllables(txt):
    txt = re.sub(r"[^ऀ-ॿ ]", " ", txt)
    n = 0
    for i, ch in enumerate(txt):
        o = ord(ch)
        nxt = txt[i+1] if i + 1 < len(txt) else ""
        if 0x0905 <= o <= 0x0914: n += 1                       # independent vowel
        elif 0x0915 <= o <= 0x0939 or 0x0958 <= o <= 0x095F:   # consonant
            if nxt == "्": continue                        # inside a conjunct
            if nxt in ("", " ") and i > 0 and txt[i-1] != " ": continue  # Marathi drops the final inherent a (तेज = tej)
            n += 1
    return n
RATE = m.get("vo_syllables_per_s", 3.0)
PAUSE = m.get("vo_pause_s", 0.45)
vo = sorted(m["voiceover"], key=lambda v: v["start"])
prev_end = -1; prev = None
for v in vo:
    est = syllables(v["text"]) / RATE + v["text"].count("…") * PAUSE
    v["_est"] = round(est, 2)
    if v["start"] < 0 or v["start"] + v["slot_s"] > L + eps: E.append(f"VO {v['id']}: outside film")
    if est > v["slot_s"] + 0.25: E.append(f"VO {v['id']}: estimated {est:.1f}s > slot {v['slot_s']}s")
    if v["start"] < prev_end - eps: E.append(f"VO {v['id']} overlaps {prev}")
    prev_end = v["start"] + v["slot_s"]; prev = v["id"]

def words(txt): return len([w for w in re.split(r"\s+", re.sub(r"[…,.!।]", " ", txt)) if w])
for c in m["cards"]:
    need = max(m.get("card_min_s", 2.0), 0.6 + words(c["text"]) * m.get("card_s_per_word", 0.35))
    dur = c["end"] - c["start"]
    c["_need"] = round(need, 2)
    if dur + eps < need: E.append(f"card {c['id']}: {dur:.1f}s on screen, needs {need:.1f}s for {words(c['text'])} words")
    if c["start"] < 0 or c["end"] > L + eps: E.append(f"card {c['id']}: outside film")
    if c.get("unconfirmed"): W.append(f"card {c['id']}: shows UNCONFIRMED facts — placeholder only")
for a in m.get("audio_cues", []):
    if not 0 <= a["t"] <= L: E.append(f"audio cue {a['id']} at {a['t']} outside film")
if budget:
    tests = {b.get("test") for b in budget["batches"]}
    for s in shots:
        for tid in s.get("tests", []):
            if tid not in tests: E.append(f"{s['id']}: test {tid} not in budget")
for s in shots:
    if s["start"] < m.get("opening_s", 15) and not s.get("poc"): E.append(f"{s['id']}: opening shot has no proof-of-concept route")
json.dump(m, open(sys.argv[1].replace(".json", ".checked.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for w in W: print("WARN ", w)
for e in E: print("ERROR", e)
print(f"{len(shots)} shots, {len(vo)} VO lines ({sum(v['slot_s'] for v in vo):.1f}s of slots), {len(m['cards'])} cards; "
      f"relief-to-life x{len(motif)}; {len(E)} errors, {len(W)} warnings")
sys.exit(1 if E else 0)
