# Writer brief — Kosher Cruise Operations Manual V1.0 (Hebrew)

You are writing chapters of an official operations manual for a cruise company running kosher group cruises.
Audience: a mashgiach (kosher supervisor) who may never have worked on a cruise ship; also group manager, rabbi, ship management.

## Files to read first (all of them)
- `/home/user/TZVISHA/manual/content/lib.py` — the helper functions you must use (h2, h3, p, lead, note, ul, steps, callout, table, resp, checklist, checkform, flow, timeline, figure, tiles, matrix, two, blessing…). Read the docstring on `e()` for inline markup.
- `/home/user/TZVISHA/manual/content/part_a.py` — the finished Part A. **Match its style, depth, tone and structure exactly.** It is your template.
- `/home/user/TZVISHA/manual/legacy/build_v012.py` — the previous edition (V0.12): the **content source**. Every professional instruction in the chapters you cover must survive (reworded/merged is fine; meaning must not change, mandatory rules must not become recommendations, nothing may be dropped).
- `/root/.claude/uploads/5ef7330e-99c5-549b-9e79-ca2d94e671d9/3fad300c-Kosher_Cruise_Manual_V011.pdf` — the original V0.11 (27 pages; read with the Read tool, `pages` param, max 20 pages per call). Check that nothing from it was lost in V0.12; if something was, restore it.

## Hard rules
1. **Do not invent halachic rulings or leniencies.** Operational detail (who/when/how to coordinate, what to check) may be elaborated from the source's principles; halachic content only as stated in the sources or in the "binding decisions" below. Anything halachic and not settled → mark `{רב}` and phrase as "לפי הוראת הרב האחראי".
2. No fixed clock times for Shabbat/prayers/meals as rules (they vary by route, ship position, ship clock, group plan). The two Shabbat-morning alternatives from the source keep their example times but are labelled planning alternatives.
3. Terminology (use consistently): המשגיח; הרב האחראי; מנהל הקבוצה; השף הראשי; מנהל המסעדה; צוות האונייה; "השף הכשר (KOSHER CHEF)" = how the mashgiach is presented to crew; חתימה = the mashgiach's signature-seal; קוד צבעים: אדום בשרי / כחול חלבי / ירוק פרווה.
4. Status tags in text — use them at the start of list items / sentences wherever the status is clear:
   `{חובה}` mandatory · `{אסור}` forbidden · `{מומלץ}` recommended, not mandatory · `{תיאום}` needs advance coordination with the ship · `{רב}` needs the rabbi's ruling · `{מבנה}` implementation depends on the ship's layout.
5. Language: clear, unambiguous, professional, authoritative, rich but natural Hebrew; no machine-sounding filler; no vague "יש לוודא" where you can state who does what and when. No needless repetition. Short sentences. Use the en dash "–" (not hyphen) for asides, "־" (maqaf) after Hebrew prefixes before digits/Latin (e.g. "כ־30", "ב־LED"), and ״ ׳ for gershayim/geresh.
6. Every chapter body starts with `resp(who, when, coordinate-with, rabbi-approval)` then a `lead(...)` sentence, like Part A.
7. Make clear in every chapter: who is responsible, what to do, when, with whom to coordinate, what the mashgiach checks, what is forbidden without approval, what requires the rabbi. Separate the mashgiach's responsibility from the group manager's, the rabbi's and the ship crew's. Don't assign the mashgiach responsibility for things outside his control — define his duty to coordinate and verify instead.
8. Add diagrams where they aid understanding, using `figure(flow([...]), caption)`, `timeline`, `tiles`, `matrix`, or small tables. Principle-level, adaptable to any ship.
9. Do not make pages cramped: prefer several focused chapters of 1–2 pages over one overloaded chapter. Tables: max 3–4 columns, short cells.
10. Cross-references use the chapter numbers in the map below (e.g. "פרק 14").

## Binding decisions from the owner (already approved wording-level decisions)
- יין: נפתח ונמזג רק בידי המשגיח או האחראי היהודי מטעם הקבוצה. מלצרי האונייה אינם נוגעים ביין.
- בישול ישראל: המשגיח מדליק בעצמו. ציוד שנשאר דולק במשך הלילה – הדלקתו בפיקוח המשגיח. (Marked {רב}: whether, per Maran, the mashgiach must also place the pot on the fire — open question for the rabbi; do not decide.)
- הפרשת חלה: מדי יום, בידי המשגיח בלבד, מכל לישה שיש בה שיעור (the quantities 1.2 ק״ג בלי ברכה / 1.666 ק״ג בברכה and the bracha depend on the rabbi — keep as in V0.12 chapter 7 and mark {רב}).
- עירוב חצרות: שכירות רשות מהקפטן (או מנהל המלון) + עירוב פת, as in V0.12 chapter 10; whole topic marked {רב} for review.
- טבילת כלים אינה נדרשת – הציוד נשאר בבעלות האונייה.
- פירות וירקות: כל משגיח נדרש לבקיאות בהלכות בדיקת תולעים; no detailed species procedure.
- תקלת כשרות: עוצרים, מונעים שימוש, ושואלים את הרב מה לעשות.
- חתימה/חותמת = חתימת המשגיח. לא נדרש יומן חותמות.
- אספקה: בדרך כלל כל המזון מועלה לפני ההפלגה; אין אספקה מחודשת.
- ימי טיול: אם מכינים אוכל ארוז (בדרך כלל כריכים) – המשגיח בודק מה מכינים ואיך; אריזה וחתימה בפיקוחו.
- שאר האונייה אינה כשרה, אלא אם יש מתחם נפרד שמשגיח מפקח עליו.
- מספר המשגיחים: לפי גודל הקבוצה ובהחלטת בעל הבית (המארגן).
- ירידה מהאונייה: מוצרים סגורים וחתומים מותר להוריד; מה שאינו סגור – לא.
- אלרגיות ותזונה מיוחדת: כל מקרה לגופו, מאספקת האונייה או מבחוץ, לפי אישור הרב.
- הכשרים ומוצרים: לפי הרב האחראי בכל הפלגה.
- כוסות, גביע וצלחת להבדלה: לא מביאים מהבית; המשגיח מארגן אותם באונייה ומכין בבית הכנסת לפני ההבדלה.
- אין קרוזים בפסח (do not mention Pesach).
- הוראות הבטיחות והחירום של האונייה גוברות תמיד על שילוט ונוהלי שבת.

## Chapter map (final numbering)
Part A: 1 תפקיד המשגיח · 2 מדיניות הכשרות · 3 דרישות מקדימות · 4 ציוד · 5 עלייה מוקדמת, סיור ופגישת פתיחה
Part B (הקמת מערך הכשרות): 6 קבלת המטבח והציוד · 7 הכשרת המטבח והציוד · 8 חלוקת עמדות העבודה · 9 המסעדה ופסי ההגשה · 10 סימון והפרדת כלים · 11 מחסנים ומקררים · 12 הדרכת עובדים ראשונית
Part C (עבודה יומיומית): 13 סדר יום המשגיח ופתיחת המטבח · 14 בישול ישראל · 15 חומרי גלם ואספקה · 16 קצבייה והפשרת מזון · 17 מטבח חם · 18 פס קר ובדיקת ירקות ופירות · 19 מאפייה, הפרשת חלה ופת ישראל · 20 קונדיטוריה · 21 שטיפת כלים · 22 סגירת המטבח
Part D (המסעדה והשירות לנוסעים): 23 הפרדת מתחמים, מלצרים ומסלולי שירות · 24 תיאום תפריטים ופתיחת ארוחות · 25 פיקוח במהלך הארוחות ומעבר בין ארוחות · 26 שירותי קפה ומשקאות · 27 מנות מיוחדות, אלרגיות ועוגות יום הולדת · 28 ארוחות ארוזות ושירותים מיוחדים · 29 יין, שאר האונייה ושירות לנוסעים
Part E (שבת באונייה): 30 תכנון השבת · 31 הכנת המטבח ושמירת מזון חם · 32 עירוב חצרות · 33 חדרי הנוסעים, נרות ומעלית שבת · 34 בית הכנסת · 35 זמני תפילות ושחרית של שבת · 36 סעודות השבת · 37 הבדלה, מוצאי שבת וארוחת פיצה
Part F (ניהול ובקרה): 38 חלוקת אחריות בין המשגיחים ותקשורת עם הצוות · 39 ניהול זמני פעילות, ימי ים וימי טיול · 40 שאלות ותקלות כשרות · 41 סיום ההפלגה · 42 דוחות והפקת לקחים
Appendices: א הוראות עבודה לצוות (עברית/אנגלית) · ב תפריטים לדוגמה · ג רשימות ביקורת · ד טופסי תיאום · ה Pre-Cruise Requirements (English) · ו מילון מונחים · ז מדריך לנוסעים · ח תקציר יום העבודה · ט נושאים לאישור הרב · י אנשי קשר · יא ערכת שילוט · יב מפרט הדפסה

## Output format
A Python module exposing `PART`, exactly like part_a.py:
```python
# -*- coding: utf-8 -*-
from lib import *
chN = ( resp(...) + lead(...) + h2(...) + ... )
PART = {"id": "b", "kicker": "חלק ב׳", "title": "...", "intro": "one sentence",
        "chapters": [ {"key": "6", "num": "6", "title": "...", "sub": "...", "body": ch6}, ... ]}
```
Verify before finishing: `cd /home/user/TZVISHA/manual && python3 build.py && node render.js screen` must run with `overflow: []` and no console errors (the build skips parts that don't exist yet; other writers are creating sibling files — touch only your own file). Then render 2–3 of your pages to PNG (`pdftoppm -r 60 -png -f N -l N Kosher_Cruise_Manual_V1.0.pdf /tmp/claude-0/-home-user-TZVISHA/5ef7330e-99c5-549b-9e79-ca2d94e671d9/scratchpad/<yourprefix>`) and look at them with the Read tool to check RTL, punctuation, tags and that nothing looks broken or cramped. Find your page numbers in `build_report.json` (`keys`). Note: several writers run build.py concurrently — if a build fails because of someone else's half-written file, wait and retry; never edit their files.

## Final report (your reply)
1. Chapters written and approximate page count each.
2. **Restored**: anything present in V0.11 but missing/weakened in V0.12 that you put back (quote it).
3. **Merged**: duplicates you unified and where.
4. **Added**: operational elaborations that are not in the sources (so they can be reviewed).
5. **For the rabbi**: every point you marked {רב} or were unsure about.
6. **Contradictions** between V0.11 and V0.12 you found (don't resolve silently — list them).
