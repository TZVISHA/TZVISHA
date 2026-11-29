"""Splits the full book into separate printable kits (kits/*.pdf), using the page numbers from build_report.json."""
import json, pathlib, pypdf
HERE = pathlib.Path(__file__).parent
k = json.loads((HERE / "build_report.json").read_text())["keys"]
src = pypdf.PdfReader(HERE / "Kosher_Cruise_Manual_V1.0.pdf")
KITS = [
    ("Kit_1_Crew_Instructions_HE-EN.pdf", "app-a", "app-b"),
    ("Kit_2_Sample_Menus.pdf", "app-b", "app-c"),
    ("Kit_3_Checklists_and_Forms.pdf", "app-c", "app-e"),
    ("Kit_4_PreCruise_Requirements_EN.pdf", "app-e", "app-f"),
    ("Kit_5_Signage.pdf", "app-k", "app-l"),
    ("Kit_6_For_the_Rabbi.pdf", "app-i", "app-j"),
]
out = HERE / "kits"; out.mkdir(exist_ok=True)
for name, a, b in KITS:
    w = pypdf.PdfWriter()
    for i in range(k[a] - 1, k[b] - 1):
        w.add_page(src.pages[i])
    w.write(out / name)
    print(name, k[b] - k[a], "pages")
