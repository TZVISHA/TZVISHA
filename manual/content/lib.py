# -*- coding: utf-8 -*-
"""Building blocks for the Kosher Cruise Operations Manual (V1.0).

Text markup accepted by e():
  **bold**                       -> <strong>
  {חובה} {אסור} {מומלץ} {תיאום} {רב} {מבנה}  -> status badges (see TAGS)
Everything else is HTML-escaped.
"""
import html, math, re

TAGS = {
    "חובה":  ("must",  "חובה"),
    "אסור":  ("never", "אסור"),
    "מומלץ": ("rec",   "מומלץ"),
    "תיאום": ("coord", "בתיאום מראש"),
    "רב":    ("rabbi", "באישור הרב האחראי"),
    "מבנה":  ("ship",  "בהתאם למבנה האונייה"),
}

def tag(k):
    cls, label = TAGS[k]
    return f'<span class="tag {cls}">{label}</span>'

def e(s):
    s = html.escape(s, quote=False)
    parts = s.split("**")
    s = "".join(f"<strong>{x}</strong>" if i % 2 else x for i, x in enumerate(parts))
    return re.sub(r"\{(חובה|אסור|מומלץ|תיאום|רב|מבנה)\}", lambda m: tag(m.group(1)), s)

def en(s):
    """English text (LTR) with **bold** support."""
    s = html.escape(s, quote=False)
    parts = s.split("**")
    return "".join(f"<strong>{x}</strong>" if i % 2 else x for i, x in enumerate(parts))

# ------------------------------------------------------------------ text blocks
def h2(t): return f"<h2>{e(t)}</h2>"
def h3(t): return f"<h3>{e(t)}</h3>"
def p(t, cls=""): return f'<p class="{cls}">{e(t)}</p>'
def lead(t): return f'<p class="lead">{e(t)}</p>'
def note(t): return f'<p class="note">{e(t)}</p>'
def ul(items, cls=""): return f'<ul class="{cls}">' + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"
def steps(items, start=1):
    return f'<ol class="steps" style="counter-reset: st {start-1}">' + "".join(f"<li>{e(i)}</li>" for i in items) + "</ol>"
def callout(title, text, kind="info"):
    return f'<div class="callout {kind}"><div class="ct">{e(title)}</div><div>{e(text)}</div></div>'
def blessing(t): return f'<div class="blessing">{e(t)}</div>'
def blessing_en(t): return f'<div class="blessing en-b" dir="ltr" lang="en">{en(t)}</div>'
def raw(h): return h

def table(head, rows, widths=None, cls="", keycol=True):
    cols = ""
    if widths:
        cols = "<colgroup>" + "".join(f'<col style="width:{w}">' for w in widths) + "</colgroup>"
    th = "".join(f"<th>{e(h)}</th>" for h in head)
    body = ""
    for r in rows:
        cells = []
        for i, c in enumerate(r):
            if isinstance(c, tuple):
                cells.append(f'<td class="{c[1]}">{e(c[0])}</td>')
            else:
                cells.append(f'<td class="{"k" if (i == 0 and keycol) else ""}">{e(c)}</td>')
        body += "<tr>" + "".join(cells) + "</tr>"
    return f'<table class="{cls}">{cols}<thead><tr>{th}</tr></thead><tbody>{body}</tbody></table>'

def two(a, b): return f'<div class="two"><div>{a}</div><div>{b}</div></div>'

# ------------------------------------------------------------------ responsibility strip
def resp(who, when, coord, rabbi="לפי הצורך"):
    cells = [("אחריות", who), ("מועד", when), ("תיאום מול", coord), ("אישור הרב", rabbi)]
    inner = "".join(f'<div><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in cells)
    return f'<div class="resp">{inner}</div>'

# ------------------------------------------------------------------ forms
def checklist(items, cls=""):
    return f'<ul class="check {cls}">' + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"

def checkform(items, cols=("✓", "פריט", "הערות")):
    """Checklist table with a tick box and a notes column."""
    rows = "".join(f'<tr><td class="box"><span></span></td><td>{e(i)}</td><td></td></tr>' for i in items)
    return ('<table class="checkform"><colgroup><col style="width:7%"><col style="width:58%"><col style="width:35%"></colgroup>'
            f'<thead><tr><th>{cols[0]}</th><th>{cols[1]}</th><th>{cols[2]}</th></tr></thead><tbody>{rows}</tbody></table>')

def fill(label, cls=""):
    return f'<div class="fill {cls}"><span>{e(label)}</span><span class="line"></span></div>'

def signrow(*labels):
    return '<div class="sign">' + "".join(fill(l) for l in labels) + "</div>"

def lines(n=5): return '<div class="lines">' + "<div></div>" * n + "</div>"

# ------------------------------------------------------------------ diagrams (HTML/CSS)
def flow(steps_, cls=""):
    """Process chain, right-to-left. steps_: list of (title, text) or str."""
    out = []
    for i, s in enumerate(steps_):
        t, d = (s, "") if isinstance(s, str) else s
        out.append(f'<div class="fs"><div class="fn">{i+1}</div><b>{e(t)}</b>{f"<span>{e(d)}</span>" if d else ""}</div>')
        if i < len(steps_) - 1:
            out.append('<div class="fa">◀</div>')
    return f'<div class="flow {cls}">{"".join(out)}</div>'

def timeline(items):
    """Vertical timeline: list of (label, text)."""
    li = "".join(f'<li><span class="tl-k">{e(k)}</span><span class="tl-v">{e(v)}</span></li>' for k, v in items)
    return f'<ol class="timeline">{li}</ol>'

def figure(inner, caption):
    return f'<figure class="fig">{inner}<figcaption>{e(caption)}</figcaption></figure>'

def tiles(items, cols=3, cls=""):
    """items: (title, text, color-class)"""
    t = "".join(f'<div class="tile2 {c}"><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b, c in items)
    return f'<div class="tiles2 c{cols} {cls}">{t}</div>'

def matrix(roles, rows):
    """Responsibility matrix. rows: (task, [marks per role]) where mark in {'A','C','I',''}"""
    sym = {"A": '<span class="mx a">●</span>', "C": '<span class="mx c">◐</span>', "I": '<span class="mx i">○</span>', "": ""}
    th = "<th>נושא</th>" + "".join(f"<th>{e(r)}</th>" for r in roles)
    body = "".join("<tr><td class='k'>" + e(t) + "</td>" + "".join(f"<td class='c'>{sym[m]}</td>" for m in ms) + "</tr>"
                   for t, ms in rows)
    w = 100 - 15 * len(roles)
    cols = f'<col style="width:{w}%">' + "".join('<col style="width:15%">' for _ in roles)
    return (f'<table class="matrix"><colgroup>{cols}</colgroup><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table>'
            '<p class="legend"><span class="mx a">●</span> אחראי לביצוע &nbsp; <span class="mx c">◐</span> שותף / מתאם &nbsp; '
            '<span class="mx i">○</span> מקבל עדכון</p>')

# ------------------------------------------------------------------ ornaments
def rose(size=300, op=1.0):
    c = 150; g = []
    for r, w in ((146, 1.2), (138, .5), (118, .8), (60, .6), (52, .4)):
        g.append(f'<circle cx="{c}" cy="{c}" r="{r}" stroke-width="{w}"/>')
    for k in range(72):
        a = math.radians(k * 5); r1 = 138 if k % 2 else 130
        g.append(f'<line x1="{c+r1*math.sin(a):.1f}" y1="{c-r1*math.cos(a):.1f}" x2="{c+146*math.sin(a):.1f}" y2="{c-146*math.cos(a):.1f}" stroke-width=".5"/>')
    def star(n, R, r, rot):
        pts = []
        for k in range(2 * n):
            a = math.radians(rot + k * 180 / n); rr = R if k % 2 == 0 else r
            pts.append(f"{c+rr*math.sin(a):.1f},{c-rr*math.cos(a):.1f}")
        return f'<polygon points="{" ".join(pts)}" stroke-width=".8"/>'
    g.append(star(8, 112, 26, 22.5)); g.append(star(4, 132, 22, 0))
    for k in range(4):
        a = math.radians(k * 90)
        g.append(f'<polygon points="{c},{c} {c+132*math.sin(a):.1f},{c-132*math.cos(a):.1f} {c+22*math.sin(a+math.pi/4):.1f},{c-22*math.cos(a+math.pi/4):.1f}" fill="currentColor" fill-opacity=".35" stroke="none"/>')
    g.append(f'<circle cx="{c}" cy="{c}" r="6" fill="currentColor" stroke="none"/>')
    return (f'<svg viewBox="0 0 300 300" width="{size}" height="{size}" fill="none" stroke="currentColor" '
            f'style="opacity:{op}">{"".join(g)}</svg>')

EMBLEM = ('<svg viewBox="0 0 100 100" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="50" cy="50" r="46"/>'
          '<circle cx="50" cy="50" r="40" stroke-width=".8"/><path d="M22 58 q7 -7 14 0 t14 0 t14 0 t14 0"/>'
          '<path d="M26 68 q6 -6 12 0 t12 0 t12 0 t12 0" stroke-width="1.1"/>'
          '<path d="M50 22 v26 M38 34 h24 M50 48 l-10 -6 M50 48 l10 -6" stroke-width="1.4"/></svg>')

_I = ('<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" '
      'stroke-linejoin="round">{}</svg>')
ICONS = {k: _I.format(v) for k, v in {
    "hand": '<path d="M24 34V14a3 3 0 0 1 6 0v16M30 30V10a3 3 0 0 1 6 0v20M36 30V13a3 3 0 0 1 6 0v21M42 34v-8a3 3 0 0 1 6 0v12c0 10-7 18-16 18h-2c-6 0-10-3-13-8l-6-10a3 3 0 0 1 5-3l4 5"/>',
    "pot": '<path d="M12 30h40v6a14 14 0 0 1-14 14H26a14 14 0 0 1-14-14z"/><path d="M8 30h48M24 22c-2-3 2-5 0-8M32 22c-2-3 2-5 0-8M40 22c-2-3 2-5 0-8"/>',
    "knife": '<path d="M10 44 46 12a5 5 0 0 1 7 7L22 52z"/><path d="M22 52l-6 4-6-6 4-6M30 30l6 6"/>',
    "egg": '<path d="M32 8c10 0 18 14 18 26a18 18 0 0 1-36 0C14 22 22 8 32 8z"/><path d="M26 36a6 6 0 0 0 6 6"/>',
    "coldplate": '<circle cx="32" cy="34" r="20"/><circle cx="32" cy="34" r="12"/><path d="M32 6v6M32 56v2M22 9l2 5M42 9l-2 5"/>',
    "bread": '<path d="M10 40c0-12 10-20 22-20s22 8 22 20c0 3-2 6-6 6H16c-4 0-6-3-6-6z"/><path d="M22 26l-4 18M32 22v24M42 26l4 18"/>',
    "cake": '<path d="M12 50h40V34H12zM12 42c5 4 9 4 13 0s9-4 14 0 9 4 13 0M32 34V24M32 18c-2-2-2-5 0-8 2 3 2 6 0 8z"/>',
    "pizza": '<path d="M32 8 56 52H8z"/><path d="M14 42c12 4 24 4 36 0"/><circle cx="30" cy="30" r="3"/><circle cx="36" cy="40" r="3"/><circle cx="24" cy="42" r="2.5"/>',
    "cloche": '<path d="M10 46h44M8 52h48M32 18v-4M28 14h8"/><path d="M14 46a18 18 0 0 1 36 0"/>',
    "drop": '<path d="M32 8s16 18 16 30a16 16 0 0 1-32 0C16 26 32 8 32 8z"/><path d="M24 40a8 8 0 0 0 8 8"/>',
    "candles": '<path d="M22 26h8v30h-8zM36 26h8v30h-8z"/><path d="M26 22c-3-3-1-7 0-10 1 3 3 7 0 10zM40 22c-3-3-1-7 0-10 1 3 3 7 0 10zM16 56h34"/>',
    "cup": '<path d="M12 28h34v10a14 14 0 0 1-14 14h-6a14 14 0 0 1-14-14z"/><path d="M46 32h4a6 6 0 0 1 0 12h-5M20 20c-2-3 2-5 0-8M29 20c-2-3 2-5 0-8M38 20c-2-3 2-5 0-8M10 56h40"/>',
    "chef": '<path d="M18 30a10 10 0 0 1 4-19 12 12 0 0 1 20 0 10 10 0 0 1 4 19v14H18z"/><path d="M18 50h28M24 36v8M32 36v8M40 36v8"/>',
    "box": '<path d="M8 22 32 10l24 12v24L32 58 8 46z"/><path d="M8 22l24 12 24-12M32 34v24M20 16l24 12"/>',
    "manager": '<circle cx="32" cy="20" r="9"/><path d="M14 56c0-11 8-18 18-18s18 7 18 18"/><path d="M29 38l3 8 3-8"/>',
    "trolley": '<path d="M10 14h8l6 28h26M22 34h30l4-16H20"/><circle cx="26" cy="50" r="4"/><circle cx="46" cy="50" r="4"/>',
    "check": '<rect x="12" y="10" width="40" height="46" rx="4"/><path d="M22 10V6h20v4M20 28l4 4 8-8M20 44l4 4 8-8M38 30h8M38 46h8"/>',
    "ship": '<path d="M8 40h48l-6 12H14z"/><path d="M16 40V28h32v12M24 28V18h16v10M30 18v-8"/><path d="M6 58q6-4 13 0t13 0 13 0 13 0"/>',
    "book": '<path d="M32 16c-6-4-14-5-22-4v38c8-1 16 0 22 4 6-4 14-5 22-4V12c-8-1-16 0-22 4z"/><path d="M32 16v38"/>',
    "people": '<circle cx="22" cy="22" r="7"/><circle cx="44" cy="22" r="7"/><path d="M8 52c0-9 6-15 14-15s14 6 14 15M30 52c0-9 6-15 14-15s14 6 14 15"/>',
}.items()}

def icon(k): return f'<span class="ic">{ICONS[k]}</span>'

# ------------------------------------------------------------------ simple edition blocks
def dos(items):
    return '<ul class="dos">' + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"

def donts(items):
    return '<ul class="donts">' + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"

def ask_rabbi(text):
    return f'<div class="askrabbi"><b>שואלים את הרב</b>{e(text)}</div>'

def remember(text):
    return f'<div class="remember"><b>לזכור</b>{e(text)}</div>'
