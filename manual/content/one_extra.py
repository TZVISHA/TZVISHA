# -*- coding: utf-8 -*-
"""Working appendices for the single combined edition (guide + everything needed on board, in one PDF).
Reuses the data of the full book in compact layouts."""
import html as _h
from lib import *
import staff_data
import appendices as A

CH = []
def add(key, label, title, sub, body, **kw):
    d = {"key": key, "num": "", "label": label, "title": title, "sub": sub, "body": body, "cls": "sh"}
    d.update(kw); CH.append(d)

# ------------------------------------------------------------------ crew instructions
gen = getattr(A, "GENERAL", None)
intro = (
    lead("עמוד לכל מחלקה, בעברית ובאנגלית. מדפיסים את העמוד, מעבירים למינציה ותולים בעמדה. "
         "בכל ההוראות המשגיח מכונה **השף הכשר – KOSHER CHEF**.") +
    raw('<div class="glist">' + "".join(
        f'<div class="gi"><b>{i}. {e(d["he"])} <i dir="ltr">{_h.escape(d["en"])}</i></b></div>'
        for i, d in enumerate(staff_data.DEPTS, 1)) + '</div>')
)
if gen:
    intro += h2("כללי יסוד לכל העובדים · GENERAL RULES – ALL STAFF") + table(
        ["#", "עברית", "English"], [[str(i), r[0], r[1]] for i, r in enumerate(gen, 1)], ["6%", "47%", "47%"])
add("x-crew", "ערכה א׳", "הוראות עבודה לצוות האונייה", "14 מחלקות · עברית ואנגלית", intro, icon="people")
for i, d in enumerate(staff_data.DEPTS, 1):
    add(f"x-dept-{d['key']}", f"ערכה א׳ · {i}/14", d["he"], d["en"], A.dept_body(d),
        icon=d["icon"], sub_ltr=True, toc=False, cls="card")

# ------------------------------------------------------------------ checklists (compact, two per row)
def mini(t, when, items):
    return f'<div class="mini"><h3>{e(t)}</h3><p class="mwhen">{e(when)}</p>{checklist(items)}</div>'

forms = A.FORMS
body = lead("כל הרשימות בעמודים ספורים, לסימון מהיר. מצלמים או מדפיסים את העמוד הדרוש לכל יום ולכל שבת.")
for i in range(0, len(forms), 2):
    pair = forms[i:i + 2]
    cells = "".join(mini(t, when, items) for t, when, heads, items in pair)
    body += f'<div class="two minis">{cells}</div>'
body += signrow("תאריך", "שם המשגיח", "חתימה")
add("x-forms", "ערכה ב׳", "רשימות ביקורת", f"{len(forms)} רשימות לסימון – מהיציאה מהבית ועד סיום ההפלגה", body, icon="check")

add("x-times", "ערכה ב׳ · טפסים", "טופס תיאום זמנים ושבת", "למילוי בכל הפלגה, בשיתוף מנהל הקבוצה והאונייה",
    A.form_d1 + h2("תיאום שבת") + A.form_d2, icon="check", toc=False)

# ------------------------------------------------------------------ English requirements
add("x-req", "ערכה ג׳", "דרישות מקדימות לחברת האוניות", "PRE-CRUISE REQUIREMENTS · ENGLISH", A.req_html + A.req_fill,
    icon="ship", sub_ltr=True)

# ------------------------------------------------------------------ menus (compact)
if A.menus_data:
    mb = (callout("תפריטים לתכנון מראש – לא סטנדרט מחייב",
                  "בסיס לתכנון מול השף, מתפריטי הפלגה קודמת. כל תפריט נבדק ומאושר מחדש בכל הפלגה. "
                  "מנות בעייתיות הוסרו; הרשימה המלאה שלהן – בספר הנהלים המלא.", "rabbi") +
          h3("הסטנדרט המחייב") + ul(A.menus_data.STANDARD))
    for m in A.menus_data.MENUS:
        if not m["sections"]:
            continue
        sections, cond = A.clean_menu(m)
        typ = {"meat": "בשרי", "dairy": "חלבי", "pareve": "פרווה"}.get(m.get("type"), "")
        secs = "".join(
            f'<div class="cm-s"><b>{e(s["he"])}</b> ' +
            " · ".join(f'{e(it["he"])} <span dir="ltr">({_h.escape(it["en"])})</span>' for it in s["items"]) + "</div>"
            for s in sections)
        mb += (f'<div class="cmenu"><div class="menu-h"><b>{e(m["he"])} · <span dir="ltr">{_h.escape(m["en"])}</span></b>'
               f'<span class="mt {m.get("type","")}">{typ}</span></div>{secs}</div>')
    add("x-menus", "ערכה ד׳", "תפריטים לדוגמה", "דו־לשוני, לשימוש השף · בסיס לתכנון מראש", mb, icon="cloche")

# ------------------------------------------------------------------ rabbi list
add("x-rabbi", "ערכה ה׳", "נושאים לאישור הרב האחראי", "כל השאלות הפתוחות – להכרעה ולחתימה",
    table(["נושא", "השאלה לבירור", "הכרעת הרב"], [[a, b, ""] for a, b, c in A.RABBI], ["20%", "52%", "28%"], cls="form") +
    signrow("שם הרב", "חתימה", "תאריך"), icon="book")

# ------------------------------------------------------------------ signage
add("x-signs", "ערכה ו׳", "ערכת שילוט להדפסה", "SIGNAGE KIT · ENGLISH ONLY",
    lead("באנגלית בלבד, להדפסה וללמינציה. אדום – MEAT · כחול – DAIRY · ירוק – PAREVE.") +
    ul(["{חובה} תולים לפני פתיחת המטבח, ומסירים בסיום ההפלגה – בפיקוח המשגיח.",
        "{חובה} שילוט השבת אינו גובר על הוראות הבטיחות והחירום של האונייה.",
        "שלטים גדולים – עמוד מלא; בינוניים – שישה בעמוד; תוויות – 24 בעמוד, לגזירה."]),
    icon="hand", sub_ltr=True)
CH.append({"key": "x-signsheets", "num": "", "title": "שלטים", "fixed": True, "sheets": A.sheets, "toc": False})

PART = {"id": "x", "kicker": "", "title": "ערכות עבודה", "chapters": CH}
