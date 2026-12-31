# new_project.py - put a brief into a running Massing, so your AI has something to work on
import json, sys, urllib.request
def post(path, data):
    ask = urllib.request.Request("http://127.0.0.1:8000" + path, json.dumps(data).encode(), {"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(ask))
brief = json.load(open(sys.argv[1]))
draw = brief["draw"]
project = post("/projects", {"name": brief["name"]})
made = post(f"/projects/{project['id']}/generate/massing", {**brief["zoning"], "frame": draw.get("frame", False),
            "units": draw.get("units", False), "core": draw.get("core", False), "envelope": draw.get("envelope", False)})
print(f"{brief['name']}: {made['metrics']['floors']} floors, {made['metrics']['units']} homes. Project {project['id']}")
