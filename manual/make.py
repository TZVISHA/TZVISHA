"""Build the manual: python3 make.py  ->  Kosher_Cruise_Manual_V012.pdf"""
import subprocess, pathlib, pypdf
HERE = pathlib.Path(__file__).parent
subprocess.run(["python3", "build_manual.py"], cwd=HERE, check=True)
subprocess.run(["node", "render.js", "tmp.pdf"], cwd=HERE, check=True)
r = pypdf.PdfReader(HERE / "tmp.pdf"); w = pypdf.PdfWriter()
for p in r.pages: w.add_page(p)
w.add_metadata({"/Title": "ניהול הכשרות באוניות קרוז – מדריך מקצועי"})
w.write(HERE / "Kosher_Cruise_Manual_V012.pdf"); (HERE / "tmp.pdf").unlink()
print("pages:", len(r.pages))
