"""Recompute the proof-of-concept budget from data/budget.json. Usage: python3 -I tools/budget.py data/budget.json [--md]"""
import json, sys, math
b = json.load(open(sys.argv[1], encoding="utf-8")); U = b["unit_costs"]
def rows(items):
    out = []
    for it in items:
        u = U[it["unit"]]; out.append((it, u["credits"], it["jobs"] * u["credits"]))
    return out
plan = rows(b["batches"]); ret = rows(b["retakes"])
stage = {}
for it, _, t in plan: stage[it["stage"]] = stage.get(it["stage"], 0) + t
tests = {}
for it, _, t in plan:
    if "test" in it: tests[it["test"]] = tests.get(it["test"], 0) + t
P = sum(t for *_, t in plan); R = sum(t for *_, t in ret); S = P + R
total = S / (1 - b["reserve_fraction"]); reserve = total - S
bal = b["account"]["balance_credits"]; need = max(0, total - bal)
packs = sorted(b["credit_packs_offered"])
# smallest pack combination >= need (up to 3 packs)
best = None
import itertools
for n in range(1, 4):
    for combo in itertools.combinations_with_replacement(packs, n):
        if sum(combo) >= need and (best is None or sum(combo) < sum(best) or (sum(combo) == sum(best) and len(combo) < len(best))): best = combo
jobs = sum(it["jobs"] for it, *_ in plan if it["unit"] != "local")
assert abs(reserve / total - b["reserve_fraction"]) < 1e-9
md = "--md" in sys.argv
if md:
    print("| Batch | Stage | What | Unit | Jobs | Credits each | Total |\n| --- | --- | --- | --- | --- | --- | --- |")
    for it, c, t in plan + ret:
        print(f"| {it['id']} | {it.get('stage','retake')} | {it['name']} | {U[it['unit']]['model']} {U[it['unit']]['setting']} | {it['jobs']} | {c:g} | {t:g} |")
print(f"\nBilled generation jobs (first pass): {jobs}")
for k, v in stage.items(): print(f"{k}: {v:g}")
for k in sorted(tests, key=lambda x: [i for i,_,_ in plan if i.get('test')==x][0]['priority']): print(f"  test {k}: {tests[k]:g}")
print(f"Planned first pass: {P:g}\nRetake allocation: {R:g}\nSubtotal: {S:g}\nReserve (30% of total): {reserve:.1f}\nTotal budget: {total:.1f} -> round up {math.ceil(total/10)*10}")
print(f"Balance: {bal}\nNeeded on top of balance: {need:.1f}\nSmallest pack combination: {best} = {sum(best)} credits")
print("\nBy release (each carries its own 30% reserve):")
cum_need = 0
for r in (1, 2):
    p = sum(t for it, _, t in plan if it.get("release") == r); q = sum(t for it, _, t in ret if it.get("release") == r)
    tot = (p + q) / (1 - b["reserve_fraction"])
    print(f"  Release {r}: planned {p:g} + retakes {q:g} = {p+q:g}; reserve {tot-(p+q):.1f}; total {tot:.1f}")
