"""Builds the simple training booklet (owner's own words):  python3 make_booklet.py"""
import json, os, subprocess, pathlib, shutil
HERE = pathlib.Path(__file__).parent
def run(pad):
    env = dict(os.environ, MANUAL_EDITION="short", MANUAL_PARTS="booklet", MANUAL_OUT="short", MANUAL_PAD=str(pad),
               MANUAL_KICKER="חוברת הדרכת כשרות לקרוז", MANUAL_FOR="מה עושים, ומה אסור – עמוד לכל נושא")
    subprocess.run(["python3", "build.py"], cwd=HERE, check=True, env=env, stdout=subprocess.DEVNULL)
    subprocess.run(["node", "render.js", "screen"], cwd=HERE, check=True, env=env, stdout=subprocess.DEVNULL)
    return json.loads((HERE / "short_report.json").read_text())
rep = run(0)
assert not rep["overflow"], rep["overflow"]
shutil.copy(HERE / "short.pdf", HERE / "Kosher_Cruise_Training_Booklet.pdf")
print("pages:", rep["sheets"], rep["keys"])
