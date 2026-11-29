"""Full build of the manual:  python3 make.py
Produces Kosher_Cruise_Manual_V1.0.pdf (screen/office) and Kosher_Cruise_Manual_V1.0_PRINT.pdf (3mm bleed + crop marks).
Pads with notes pages so the page count is a multiple of 4."""
import json, os, subprocess, pathlib
HERE = pathlib.Path(__file__).parent
def run(pad, mode):
    env = dict(os.environ, MANUAL_PAD=str(pad))
    subprocess.run(["python3", "build.py"], cwd=HERE, check=True, env=env, stdout=subprocess.DEVNULL)
    out = subprocess.run(["node", "render.js"] + ([mode] if mode else []), cwd=HERE, check=True, env=env, capture_output=True, text=True).stdout
    print(out.strip().splitlines()[-1])
    return json.loads((HERE / "build_report.json").read_text())
rep = run(0, "screen")
pad = (-rep["sheets"]) % 4
rep = run(pad, None)
assert not rep["overflow"], rep["overflow"]
print("pages:", rep["sheets"], "padding pages:", pad)
