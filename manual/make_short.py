"""Builds the short field guide:  python3 make_short.py  ->  Kosher_Cruise_Simple_Guide_V1.0.pdf"""
import json, os, subprocess, pathlib, shutil
HERE = pathlib.Path(__file__).parent
def run(pad):
    env = dict(os.environ, MANUAL_EDITION="short", MANUAL_PARTS="short", MANUAL_OUT="short", MANUAL_PAD=str(pad))
    subprocess.run(["python3", "build.py"], cwd=HERE, check=True, env=env, stdout=subprocess.DEVNULL)
    subprocess.run(["node", "render.js", "screen"], cwd=HERE, check=True, env=env, stdout=subprocess.DEVNULL)
    return json.loads((HERE / "short_report.json").read_text())
rep = run(0); rep = run((-rep["sheets"]) % 4)
assert not rep["overflow"], rep["overflow"]
shutil.copy(HERE / "short.pdf", HERE / "Kosher_Cruise_Simple_Guide_V1.0.pdf")
print("pages:", rep["sheets"])
