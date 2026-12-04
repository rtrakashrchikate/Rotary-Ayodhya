"""Check that ComfyUI API-format workflows only use node types a ComfyUI server provides. Needs no model weights.
Usage: python3 -I tools/check_comfy_workflows.py http://127.0.0.1:8188 path/to/apps/*/workflow.api.json"""
import json, sys, urllib.request
server, files = sys.argv[1].rstrip("/"), sys.argv[2:]
nodes = json.load(urllib.request.urlopen(server + "/object_info", timeout=60))
bad = 0
for f in files:
    wf = json.load(open(f, encoding="utf-8"))
    types = {n.get("class_type") for n in wf.values() if isinstance(n, dict) and n.get("class_type")}
    missing = sorted(t for t in types if t not in nodes)
    bad += bool(missing)
    print(("MISSING " + ", ".join(missing)) if missing else "ok", f, sep="  ")
print(f"{len(files) - bad}/{len(files)} workflows fully supported by {server} ({len(nodes)} node types)")
