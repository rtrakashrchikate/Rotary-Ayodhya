"""Estimate credits for the complete 90 s teaser (all 26 shots), on quotes taken 2026-12-04.
Usage: python3 -I tools/full_production.py data/shots.json  -> writes data/full_production.json, prints a table.
Assumptions are explicit below; change them here, not in prose."""
import json, math, sys
m = json.load(open(sys.argv[1], encoding="utf-8"))
Q = {"kling_1080_per_s": 3.75, "kling_4k_per_s": 9.0, "sd_draft_6s": 18, "sd_1080_6s": 96, "veo_6s": 60,
     "nbp_2k": 2, "nbp_4k": 4}                       # all quoted via estimate_*_cost, 9:16
LOCAL = {"S17", "S22", "S24", "S25", "S26"}           # Remotion only
HERO = {"S01", "S02", "S03", "S04", "S15", "S18", "S23"}   # opening + the three key links: 4 takes
SEEDANCE = {"S03", "S15", "S20"}                     # gold-to-life / lamps: 2 drafts + 1 final as challenger
VEO = {"S04", "S12"}                                 # monumental landscape / leap comparison
rows = []; tot = {}
def add(k, v): tot[k] = tot.get(k, 0) + v
for s in m["shots"]:
    if s["id"] in LOCAL: continue
    gen_s = max(3, math.ceil(s["end"] - s["start"] + 1.0))      # +1 s handles for cutting, min 3 s
    takes = 4 if s["id"] in HERO else 3
    kf = 4 * Q["nbp_2k"] + Q["nbp_4k"]                          # 4 keyframe candidates + 1 4K master
    kl = takes * gen_s * Q["kling_1080_per_s"]
    sd = 2 * Q["sd_draft_6s"] + Q["sd_1080_6s"] if s["id"] in SEEDANCE else 0
    ve = Q["veo_6s"] if s["id"] in VEO else 0
    fin = gen_s * Q["kling_4k_per_s"]                           # chosen take re-rendered natively at 4K
    rows.append({"id": s["id"], "gen_s": gen_s, "takes": takes, "keyframes": kf, "kling": kl, "seedance": sd, "veo": ve, "final_4k": fin})
    for k in ("keyframes", "kling", "seedance", "veo", "final_4k"): add(k, rows[-1][k])
sheets = {"characters": 8 * (8 * Q["nbp_2k"] + 3 * Q["nbp_4k"]),      # Ram, Sita x3 states, Lakshman, Hanuman, Ravana storm silhouette, Vanara host
          "environments": 7 * (8 * Q["nbp_2k"] + 2 * Q["nbp_4k"]),    # E1-E7
          "hero_frame_alternatives": 10 * 4 * Q["nbp_2k"]}             # 10 hero frames, 4 extra alternatives each
for k, v in sheets.items(): add(k, v)
sub = sum(tot.values())
out = {"quotes_2026_12_04": Q, "shots": rows, "lines": tot, "subtotal": sub,
       "subtotal_without_native_4k": sub - tot["final_4k"],
       "total_with_30pct_reserve": round(sub / 0.7, 1),
       "total_without_native_4k": round((sub - tot["final_4k"]) / 0.7, 1),
       "not_quoted": ["topaz_video upscale (quote tool refuses this model)", "temp/final audio", "music"],
       "assumptions": "21 generated shots, 5 local; +1 s handles; 3 takes (4 for hero); Seedance challenger on 3 shots; Veo on 2; 4 keyframe candidates + 4K master per shot; reserve = 30% of total"}
json.dump(out, open("data/full_production.json", "w"), indent=1)
for k, v in tot.items(): print(f"{k:26s}{v:8.1f}")
print(f"{'subtotal':26s}{sub:8.1f}\n{'total incl. 30% reserve':26s}{sub/0.7:8.1f}\n{'  ...without native 4K':26s}{(sub-tot['final_4k'])/0.7:8.1f}")
