"""Build dashboard/index.html from data/*.json and the markdown registers. Usage: python3 -I tools/build_dashboard.py"""
import json, re, subprocess, sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
def md_tables(name):
    txt = (root / name).read_text(encoding="utf-8"); out = []; cur = None; heading = ""
    for line in txt.splitlines():
        if line.startswith("#"): heading = line.lstrip("# ").strip()
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if cur is None: cur = {"heading": heading, "head": cells, "rows": []}
            elif set("".join(cells)) <= set("-: "): continue
            else: cur["rows"].append(cells)
        elif cur is not None: out.append(cur); cur = None
    if cur: out.append(cur)
    return out
shots = json.load(open(root / "data/shots.checked.json", encoding="utf-8"))
budget = json.load(open(root / "data/budget.json", encoding="utf-8"))
script = json.load(open(root / "data/script.json", encoding="utf-8"))
calc = subprocess.run([sys.executable, "-I", str(root / "tools/budget.py"), str(root / "data/budget.json")], capture_output=True, text=True).stdout
data = {"shots": shots, "budget": budget, "budget_summary": calc, "script": script,
        "approvals": md_tables("12_APPROVAL_CHECKLIST.md"), "assets": md_tables("13_MISSING_ASSETS.md"),
        "schedule": md_tables("14_SCHEDULE_DEPENDENCIES.md")}
blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
tpl = (root / "tools/dashboard_template.html").read_text(encoding="utf-8")
(root / "dashboard/index.html").write_text(tpl.replace("/*DATA*/null", blob), encoding="utf-8")
print("wrote dashboard/index.html", len(blob), "bytes of data")
