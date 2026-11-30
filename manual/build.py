# -*- coding: utf-8 -*-
"""Assembles manual.html for the Kosher Cruise Operations Manual V1.0.

python3 build.py   -> manual.html   (then: node render.js)
Content lives in content/*.py; each part module exposes PART = dict(id, kicker, title, intro, chapters=[...]).
"""
import html, pathlib, sys, importlib, json
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE / "content"))
from lib import e, rose, EMBLEM, ICONS  # noqa: E402

VERSION = "1.0"
DATE = "נובמבר 2026"
STATUS = "טיוטה לאישור הרב האחראי"

import os
PART_MODULES = os.environ.get("MANUAL_PARTS", "front,part_a,part_b,part_c,part_d,part_e,part_f,appendices").split(",")
OUT = os.environ.get("MANUAL_OUT", "manual")

def load_parts():
    parts = []
    for m in PART_MODULES:
        try:
            mod = importlib.import_module(m)
        except ModuleNotFoundError as ex:
            if ex.name == m:
                print("skip", m); continue
            raise
        parts.append(mod.PART)
    return parts

# ------------------------------------------------------------------ fixed sheets
def cover():
    return f"""<div class="sheet dark cover"><div class="bgpat"></div><div class="frame"><div class="frame2">
  <div class="c-rose">{rose(560)}</div>
  <div class="c-top">KOSHER CRUISE OPERATIONS MANUAL</div>
  <div class="c-emblem">{EMBLEM}</div>
  <div class="c-kicker">ספר נהלים מקצועי</div>
  <div class="c-title">ניהול הכשרות</div>
  <div class="c-title2">באוניות קרוז</div>
  <div class="c-orn"><span></span><i>◆</i><span></span></div>
  <div class="c-for">למשגיחי כשרות, למנהלי קבוצות ולצוותי האונייה</div>
  <div class="c-scope">מההכנות להפלגה ועד סגירת המטבח</div>
  <div class="c-foot">PREMIUM PROFESSIONAL EDITION &nbsp;·&nbsp; מהדורה {VERSION}</div>
</div></div></div>"""

def half():
    return f"""<div class="sheet half"><div class="h-wrap">
  <div class="h-emblem">{EMBLEM}</div>
  <div class="h-title">ניהול הכשרות באוניות קרוז</div>
  <div class="h-sub">ספר נהלים תפעולי למערך הכשרות בהפלגות כשרות</div>
  <div class="c-orn gold"><span></span><i>◆</i><span></span></div>
  <div class="h-boxes">
    <div><b>למי הספר מיועד</b>למשגיח הכשרות – גם למי שטרם עבד באוניית קרוז – ולמנהל הקבוצה, לשף הראשי, למנהל המסעדה ולהנהלת חברת האוניות.</div>
    <div><b>מה הספר כולל</b>שבעה חלקים: הכנות להפלגה, הקמת מערך הכשרות, עבודה יומיומית, המסעדה והשירות, שבת באונייה, ניהול ובקרה, ונספחים מקצועיים להדפסה.</div>
    <div><b>עקרון היסוד</b>המשגיח שומר על רציפות הפיקוח – מקבלת חומרי הגלם ועד הגשת המנה לנוסע. בכל שאלה הלכתית – פונים לרב האחראי.</div>
  </div>
  <div class="h-ed">מהדורה {VERSION} &nbsp;·&nbsp; {DATE}<br>{STATUS} &nbsp;·&nbsp; הספר אינו מסומן כמאושר הלכתית עד לקבלת אישור בפועל</div>
</div></div>"""

def divider(part):
    items = "".join(
        f'<li><span class="dn">{e(c.get("label", "פרק " + c["num"]))}</span><span class="dl">{e(c.get("toc_title", c["title"]))}</span>'
        f'<span class="dp" data-ref="{c["key"]}"></span></li>' for c in part["chapters"] if c.get("toc", True))
    return f"""<div class="sheet dark divider" data-key="part-{part['id']}"><div class="bgpat"></div><div class="frame"><div class="frame2">
  <div class="c-rose d">{rose(600)}</div>
  <div class="d-emblem">{EMBLEM}</div>
  <div class="d-kicker">{e(part['kicker'])}</div>
  <div class="d-title">{e(part['title'])}</div>
  <div class="d-intro">{e(part.get('intro', ''))}</div>
  <div class="c-orn"><span></span><i>◆</i><span></span></div>
  <ul class="d-list {'many' if len(part['chapters']) > 9 else ''}">{items}</ul>
</div></div></div>"""

def notes_sheet():
    lines = '<div class="lines">' + "<div></div>" * 26 + "</div>"
    return ('<div class="sheet light cont"><div class="cband"><span class="cb-k">הערות</span>'
            '<span class="cb-t">מקום לרישום הערות המשגיח</span></div>'
            f'<div class="content"><h2>הערות</h2>{lines}</div>'
            f'<div class="ft"><span class="ft-ed">מהדורה {VERSION} · {STATUS}</span><span class="ft-pg"><i>◆</i><b class="pgn"></b><i>◆</i></span><span class="ft-pt"></span></div></div>')

def back():
    return f"""<div class="sheet dark back"><div class="bgpat"></div><div class="frame"><div class="frame2 b-in">
  <div class="c-rose d">{rose(600)}</div>
  <div class="c-emblem">{EMBLEM}</div>
  <div class="b-he">בכל ספק – עוצרים ושואלים</div>
  <div class="b-en">WHEN IN DOUBT, STOP AND ASK THE KOSHER CHEF</div>
  <div class="c-orn"><span></span><i>◆</i><span></span></div>
  <div class="b-small">ניהול הכשרות באוניות קרוז · ספר נהלים מקצועי · מהדורה {VERSION} · {STATUS}</div>
</div></div></div>"""

# ------------------------------------------------------------------ flow chapters
def band_html(c, part):
    big = c.get("big", c["num"])
    big_html = ICONS[c["icon"]] if c.get("icon") and not c.get("num") else e(big)
    kicker = c.get("label", f"פרק {c['num']}")
    sub = (f'<p class="sub" dir="ltr">{html.escape(c["sub"])}</p>' if c.get("sub_ltr")
           else f'<p class="sub">{e(c.get("sub", ""))}</p>')
    return (f'<div class="band"><div class="b-rose">{rose(260)}</div><div class="b-txt">'
            f'<div class="strip"><span class="num">{e(kicker)}</span><span class="sep">◆</span>'
            f'<span class="part">{e(part["kicker"] + " · " + part["title"]) if part.get("kicker") else e(part["title"])}</span></div>'
            f'<h1>{e(c["title"])}</h1>{sub}</div><div class="ch-num">{big_html}</div></div>')

def flow_section(c, part):
    attrs = {
        "data-key": c["key"],
        "data-title": c["title"],
        "data-kicker": c.get("label", f"פרק {c['num']}"),
        "data-part": part["title"],
        "data-cls": c.get("cls", ""),
    }
    a = " ".join(f'{k}="{html.escape(v)}"' for k, v in attrs.items())
    return (f'<section class="item flow" {a}><template class="bandsrc">{band_html(c, part)}</template>'
            f'<div class="body">{c["body"]}</div></section>')

def fixed(sheet_html):
    return f'<div class="item fixed">{sheet_html}</div>'

EDITION = os.environ.get("MANUAL_EDITION", "full")

def cover_short():
    return f"""<div class="sheet dark cover"><div class="bgpat"></div><div class="frame"><div class="frame2">
  <div class="c-rose">{rose(560)}</div>
  <div class="c-top">KOSHER CRUISE OPERATIONS · FIELD GUIDE</div>
  <div class="c-emblem">{EMBLEM}</div>
  <div class="c-kicker">{"המדריך למשגיח וערכות העבודה" if os.environ.get("MANUAL_ONE") else os.environ.get("MANUAL_KICKER", "המדריך הפשוט למשגיח")}</div>
  <div class="c-title">ניהול הכשרות</div>
  <div class="c-title2">באוניות קרוז</div>
  <div class="c-orn"><span></span><i>◆</i><span></span></div>
  <div class="c-for">{"הכול בקובץ אחד: המדריך, הוראות לצוות, רשימות ביקורת, תפריטים ושילוט" if os.environ.get("MANUAL_ONE") else os.environ.get("MANUAL_FOR", "עמוד אחד לכל נושא – לעבודה בשטח")}</div>
  <div class="c-scope">הפירוט המלא – בספר הנהלים, מהדורה {VERSION}</div>
  <div class="c-foot">מהדורה {VERSION} &nbsp;·&nbsp; {STATUS}</div>
</div></div></div>"""

def build():
    parts = load_parts()
    seq = [fixed(cover_short())] if EDITION == "short" else [fixed(cover()), fixed(half())]
    toc_data = []
    for part in parts:
        if part["id"] not in ("front",) and EDITION != "short":
            seq.append(fixed(divider(part)))
            toc_data.append(("part", part["kicker"] + " · " + part["title"], f"part-{part['id']}"))
        for c in part["chapters"]:
            if c.get("fixed"):
                for s in c["sheets"]:
                    seq.append(fixed(s))
            else:
                seq.append(flow_section(c, part))
            if c.get("toc", True) and (part["id"] != "front" or EDITION == "short"):
                toc_data.append((c.get("label", "פרק " + c["num"]), c.get("toc_title", c["title"]), c["key"]))
            elif c.get("toc_front"):
                toc_data.append(("", c["title"], c["key"]))
    for _ in range(int(os.environ.get("MANUAL_PAD", "0"))):
        seq.append(fixed(notes_sheet()))
    seq.append(fixed(back()))
    css = (HERE / "manual.css").read_text(encoding="utf-8")
    js = (HERE / "paginate.js").read_text(encoding="utf-8")
    page = f"""<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8">
<title>ניהול הכשרות באוניות קרוז – ספר נהלים מקצועי</title>
<style>{css}</style></head><body>
<div id="book"></div>
<div id="src">{''.join(seq)}</div>
<script>window.TOC = {json.dumps(toc_data, ensure_ascii=False)}; window.FOOT = {json.dumps(f"מהדורה {VERSION} · {STATUS}", ensure_ascii=False)};</script>
<script>{js}</script>
</body></html>"""
    (HERE / f"{OUT}.html").write_text(page, encoding="utf-8")
    print("items:", len(seq))

if __name__ == "__main__":
    build()
