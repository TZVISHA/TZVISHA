"""Build the manual: HTML -> PDF, then fix TOC page numbers (2 passes) and merge with the cover."""
import json, re, subprocess, pathlib, pypdf
HERE = pathlib.Path(__file__).parent
pm = HERE / "pagemap.json"
pm.unlink(missing_ok=True)
for _ in range(3):
    subprocess.run(["python3", "build_manual.py"], cwd=HERE, check=True, capture_output=True)
    subprocess.run(["node", "render.js"], cwd=HERE, check=True, capture_output=True)
    found = {}
    for i, page in enumerate(pypdf.PdfReader(HERE / "body.pdf").pages, 1):
        for m in re.findall(r"QQ(\d+)QQ", page.extract_text()):
            found.setdefault(m, i)
    old = json.loads(pm.read_text()) if pm.exists() else None
    pm.write_text(json.dumps(found))
    if found == old:
        break
w = pypdf.PdfWriter()
for f in ["cover.pdf", "body.pdf"]:
    for p in pypdf.PdfReader(HERE / f).pages:
        w.add_page(p)
w.add_metadata({"/Title": "ניהול הכשרות באוניות קרוז – מדריך מקצועי"})
w.write(HERE / "Kosher_Cruise_Manual_V012.pdf")
print("total pages:", len(w.pages), found)
