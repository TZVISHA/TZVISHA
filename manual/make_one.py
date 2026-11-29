"""Builds the single combined edition:  python3 make_one.py  ->  Kosher_Cruise_Guide_and_Kits_V1.0.pdf
(short guide for the mashgiach + crew instructions, checklists, forms, menus, rabbi list and signage – one PDF)."""
import json, os, subprocess, pathlib, shutil
HERE = pathlib.Path(__file__).parent
def run(pad):
    env = dict(os.environ, MANUAL_EDITION="short", MANUAL_ONE="1", MANUAL_PARTS="short_detailed,one_extra", MANUAL_OUT="one", MANUAL_PAD=str(pad))
    subprocess.run(["python3", "build.py"], cwd=HERE, check=True, env=env, stdout=subprocess.DEVNULL)
    out = subprocess.run(["node", "render.js", "screen"], cwd=HERE, check=True, env=env, capture_output=True, text=True).stdout
    print(out.strip().splitlines()[-1])
    return json.loads((HERE / "one_report.json").read_text())
rep = run(0); rep = run((-rep["sheets"]) % 4)
assert not rep["overflow"], rep["overflow"]
shutil.copy(HERE / "one.pdf", HERE / "Kosher_Cruise_Guide_and_Kits_V1.0.pdf")
print("pages:", rep["sheets"], {k: v for k, v in rep["keys"].items() if k.startswith("x-") and "dept" not in k})
