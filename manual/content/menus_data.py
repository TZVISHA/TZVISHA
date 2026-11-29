# -*- coding: utf-8 -*-
"""נספח ב׳ – תפריטים לדוגמה ותקן קולינרי: נתונים.

המקור: 26 תפריטים של הפלגה קבוצתית כשרה אחת (באנגלית בלבד).
התפריטים הם דוגמה בלבד – אינם אישור כשרות. כל הערה ("flag") היא סימון לבירור
לפי מדיניות המדריך, ולא פסיקה. שעות, תאריכים, מספרי סועדים, צבעי צלחות
ורשימות משקאות הושמטו במכוון.

מבנה:
  MENUS        – רשימת תפריטים; בכל תפריט sections → items ({"he","en","flag"}).
  STANDARD     – התקן המחייב (להבדיל מהתפריטים לדוגמה).
  FLAG_SUMMARY – כל הפריטים המסומנים, מהחמור אל הקל (נבנה אוטומטית מ־MENUS).
"""

# ───────────────────────── נוסחי הערות (flag) וסדר חומרה ─────────────────────────
# חומרה 1 – מין שאינו כשר
F_SHRIMP = "שרימפס אינו כשר – להסיר או להבהיר (תחליף מאושר)"
F_SWORD = "דג חרב – אינו מקובל ככשר; להחליף"
# חומרה 2 – מין/נתח/מוצר הטעון בירור הכשר
F_GURNARD = "לוודא את מין הדג (סימני כשרות) ואת אישור הספק"
F_SIRLOIN_FOIE = "סינטה – נתח אחוריים; טעון בירור הכשר. כבד אווז – טעון הכשר מאושר"
F_FOIE = "כבד אווז – טעון הכשר מאושר"
F_FOIE_FISH = "כבד אווז – טעון הכשר מאושר; מגש נפרד מהדגים"
F_VEAL = "צלע עגל – לוודא נתח קדמי והכשר מאושר"
F_SAUSAGE = "נקניקיות – לוודא הכשר מאושר, כולל המעי (השרוול)"
F_BOURG = "בורגיניון – במתכון הקלסי בייקון וחמאה; רק בגרסה כשרה, ביין כשר"
F_UNCONF = "סומן '???' במקור – מנה שלא אושרה; מוצר קנוי טעון הכשר מאושר"
F_BLUE = "גבינה כחולה – מוצר מיוחד; חלב ישראל בלבד ובהכשר מאושר"
F_TIRAMISU = "חלבי – חלב ישראל בלבד; ליקר/יין במתכון – רק כשר"
# חומרה 3 – חשש חלב בארוחה בשרית
F_PESTO = "פסטו – בדרך כלל מכיל פרמזן; רק בגרסה פרווה מאושרת"
F_NORMA = "אלה נורמה – במתכון הקלסי גבינת ריקוטה; רק ללא גבינה"
F_LASAGNA = "לזניה – בדרך כלל עם בשמל וגבינה; רק בגרסה ללא חלב"
F_LASAGNA_PESTO = "לזניה ופסטו – בדרך כלל עם גבינה; רק בגרסה ללא חלב וללא פרמזן"
F_GRATIN = "מוקרם – בדרך כלל עם גבינה/בשמל; לוודא ללא חלב כלל"
F_QUICHE = "קיש – בדרך כלל שמנת, גבינה ובצק חמאה; בארוחה בשרית רק פרווה לגמרי"
F_CREAM_DESSERT = "קרם בארוחה בשרית – רק קרם פרווה (לא חלבי)"
# חומרה 4 – דג ובשר באותה צלחת / באותו שולחן הגשה
F_SAME_PLATE = "דג ובשר באותה צלחת – להפריד"
F_FISH_COURSE = "דג בין המנות העיקריות הבשריות – להגיש כמנה נפרדת, בצלחת נפרדת"
F_TUNA_PLATE = "צלחת דג על שולחן בשרי – צלחות וכלי הגשה נפרדים מהבשר"
F_KIDDUSH_FISH = "דג ובשר על אותו שולחן קידוש – מגשים וכלי הגשה נפרדים"
F_KIDDUSH_MEAT = "בשר ודג על אותו שולחן קידוש – מגשים וכלי הגשה נפרדים"
# חומרה 5 – קינוחים בארוחה בשרית / פרווה בשעת התה
F_DESSERT = "קינוח בארוחה בשרית – לוודא פרווה"
F_DESSERT_SETUP = "מוגש במערך הבשרי – לוודא פרווה"
F_TEA = "שעת התה פרווה בלבד – לוודא פרווה (ללא חמאה/חלב)"
F_TEA_SHABBAT = "פרווה בלבד – לוודא; נאפה לפני שבת"
# חומרה 6 – חלב ישראל
F_CHALAV = "חלבי – חלב ישראל בלבד"
F_CHALAV_Q = "לברר אם חלבי; אם כן – חלב ישראל בלבד"
F_CHALAV_SHABBAT = "לברר אם חלבי (חלב ישראל בלבד); נאפה לפני שבת"
F_CHEESE_FISH = "חלבי – חלב ישראל בלבד; דג עם גבינה – לפי הוראת הרב"
# חומרה 7 – שבת
F_SHABBAT = "להכין לפני שבת"
F_SHABBAT_HOT = "בושל לפני שבת; אופן החימום בשבת – לפי הוראת הרב"
F_SHABBAT_HOT_FISH = "בושל לפני שבת; אופן החימום – לפי הוראת הרב. דג – בנפרד מהבשר"
# חומרה 8 – דג בארוחה בשרית (הפרדה כללית)
F_FISH = "דג בארוחה בשרית – צלחת ומגש נפרדים, בנפרד בבופה"
F_FISH_FRY = "דג בארוחה בשרית – צלחת נפרדת; טיגון בשמן נפרד מהבשר"
# חומרה 9 – דג עם חלב
F_FISH_DAIRY = "דג בארוחה חלבית עם גבינות – לפי הוראת הרב"
# חומרה 10 – אחר
F_INSECTS_BERRIES = "פירות יער – טעונים בדיקה מחרקים"
F_INSECTS_CAULI = "כרובית – טעונה בדיקה מחרקים"
F_WORDING = "במקור נכתב 'ללא בייקון' – לנקות את הניסוח בתפריט"

_SEVERITY = {
    F_SHRIMP: 1, F_SWORD: 1,
    F_GURNARD: 2, F_SIRLOIN_FOIE: 2, F_FOIE: 2, F_FOIE_FISH: 2, F_VEAL: 2,
    F_SAUSAGE: 2, F_BOURG: 2, F_UNCONF: 2, F_BLUE: 2, F_TIRAMISU: 2,
    F_PESTO: 3, F_NORMA: 3, F_LASAGNA: 3, F_LASAGNA_PESTO: 3, F_GRATIN: 3,
    F_QUICHE: 3, F_CREAM_DESSERT: 3,
    F_SAME_PLATE: 4, F_FISH_COURSE: 4, F_TUNA_PLATE: 4, F_KIDDUSH_FISH: 4,
    F_KIDDUSH_MEAT: 4,
    F_DESSERT: 5, F_DESSERT_SETUP: 5, F_TEA: 5, F_TEA_SHABBAT: 5,
    F_CHALAV: 6, F_CHALAV_Q: 6, F_CHALAV_SHABBAT: 6, F_CHEESE_FISH: 6,
    F_SHABBAT: 7, F_SHABBAT_HOT: 7, F_SHABBAT_HOT_FISH: 7,
    F_FISH: 8, F_FISH_FRY: 8,
    F_FISH_DAIRY: 9,
    F_INSECTS_BERRIES: 10, F_INSECTS_CAULI: 10, F_WORDING: 10,
}


def _i(he, en, flag=""):
    return {"he": he, "en": en, "flag": flag}


def _s(he, en, items):
    return {"he": he, "en": en, "items": items}


# הערות חוזרות ברמת התפריט
_N_SAMPLE = "תפריט לדוגמה מהפלגה אחת – אינו אישור כשרות. כל מוצר טעון הכשר שאישר הרב האחראי."
_N_FISH_MEAT = "דג ובשר באותה ארוחה: בישול נפרד, צלחות ומגשים נפרדים, והפרדה בבופה."
_N_DESSERT = "ארוחה בשרית – כל הקינוחים פרווה בלבד."

MENUS = [
    # ───────────────────────────── ארוחת בוקר ─────────────────────────────
    {"key": "breakfast", "he": "ארוחת בוקר", "en": "Breakfast", "type": "dairy",
     "source": "BREAKFAST SERVICE.doc",
     "sections": [
         _s("פירות", "Fruit", [
             _i("חצאי אשכולית", "Grapefruit halves"),
             _i("פרוסות תפוז, אננס ואבטיח", "Sliced orange, pineapple and watermelon"),
             _i("פרוסות מלון דבש ומלון כתום", "Sliced honeydew and cantaloupe melon"),
             _i("פפאיה", "Papaya"),
             _i("בננות ותפוחים", "Bananas and apples"),
             _i("ענבים ירוקים ושחורים", "Green and black grapes"),
             _i("לסירוגין: קלמנטינות ושזיפים טריים", "Alternate: fresh mandarins and plums"),
             _i("פירות משומרים לסירוגין (אפרסק, אננס, משמש, אגס)",
                "Alternating tinned fruits (peach, pineapple, apricot, pear)"),
         ]),
         _s("מוצרי חלב", "Dairy", [
             _i("מבחר גבינות (גבינה למריחה, אמנטל, גרוייר)",
                "Assorted cheeses (spreadable cheese, Emmentaler, Gruyère)", F_CHALAV),
             _i("חמאה במנות אישיות", "Portion butter", F_CHALAV),
             _i("חלב", "Milk", F_CHALAV),
             _i("יוגורט טבעי ויוגורט פירות", "Plain and fruit yoghurt", F_CHALAV),
             _i("גבינת שמנת", "Cream cheese", F_CHALAV),
         ]),
         _s("דגנים ופירות יבשים", "Cereals & Dried Fruit", [
             _i("מבחר דגני בוקר (3 סוגים)", "Assorted cold cereals (3 kinds)"),
             _i("שזיפים מיובשים", "Dried prunes"),
             _i("פירות יבשים ואגוזים: צימוקים, משמש, אגוזי מלך, תערובת טרופית, צנוברים ופיסטוקים",
                "Dried fruits and nuts: raisins, apricots, walnuts, tropical mix, pine nuts and pistachios"),
         ]),
         _s("ביצים ועמדה חמה", "Eggs & Hot Station", [
             _i("ביצים קשות", "Boiled eggs"),
             _i("ביצים לפי הזמנה: מקושקשת, חביתה, ביצת עין, חביתת חלבונים",
                "Eggs to order: scrambled, omelette, fried, egg-white omelette"),
             _i("חביתות בתוספות: סלמון מעושן, בצל, פטריות, גבינה, עשבי תיבול",
                "Assorted omelettes (smoked salmon, onions, mushrooms, cheese, fresh herbs)",
                F_CHEESE_FISH),
             _i("לסירוגין: האש בראון (לביבות תפוחי אדמה)", "Alternate: hash browns"),
         ]),
         _s("מנה חמה מתחלפת", "Rotating Hot Specials", [
             _i("פנקייק", "Pancakes", F_CHALAV_Q),
             _i("פרנץ׳ טוסט", "French toast", F_CHALAV_Q),
             _i("פריטטה פטריות עם גבינה", "Mushroom frittata with cheese", F_CHALAV),
             _i("פריטטה ירקות עם גבינה", "Vegetable frittata with cheese", F_CHALAV),
             _i("בצל מוקפץ עם גבינה", "Sautéed onions and cheese", F_CHALAV),
             _i("שקשוקה", "Shakshuka"),
             _i("לביבות סלמון מעושן", "Smoked salmon fritters"),
             _i("עגבניות צלויות", "Grilled tomatoes"),
         ]),
         _s("דגים וירקות", "Fish & Vegetables", [
             _i("סלמון מעושן עם בצל וצלפים", "Smoked salmon with onions and capers"),
             _i("סרדינים", "Sardines"),
             _i("ירקות פרוסים: מלפפון, עגבנייה, חסה, בצל סגול, פלפל, צנונית, רוקט",
                "Sliced cucumbers, tomatoes, lettuces, red onions, bell peppers, radish, rocket"),
         ]),
         _s("לחם ומאפים", "Bread & Pastry", [
             _i("לחמניות לבנות ומחיטה מלאה", "White and whole wheat rolls"),
             _i("לחם לבן פרוס ולחם כהה פרוס", "Sliced white and dark (Nordländer) bread"),
             _i("פוקאצ׳ה מתחלפת: רגילה, עגבניות, בצל", "Daily focaccia: plain, tomato, onion"),
             _i("קרואסון מרגרינה – רגיל או במילוי ריבה", "Margarine croissant – plain or jam"),
             _i("קרואסון שוקולד", "Chocolate croissant", F_CHALAV_Q),
             _i("מאפינס במבחר מתחלף", "Assorted muffins (daily alternate)", F_CHALAV_Q),
         ]),
         _s("ממרחים", "Spreads", [
             _i("ריבת תות במנות אישיות", "Strawberry jam (individual)"),
             _i("דבש במנות אישיות", "Honey (individual)"),
             _i("מרמלדות ב־5 טעמים", "Marmalades (5 flavours)"),
         ]),
     ],
     "notes": [
         _N_SAMPLE,
         "במקור נכתב ליד מוצרי החלב 'kosher' / 'kosher type' בלבד, בלי ציון חלב ישראל – טעון בירור מול הרב האחראי לפני ההפלגה.",
         "במקור צוין בחלק מהימים שארוחת הבוקר הוגשה בכלי הבשר – ארוחה חלבית מוגשת במערך החלבי בלבד; להבהיר מול מנהל המסעדה.",
         "בשבת אין מנות חמות בארוחת הבוקר – ראו ״ארוחת בוקר של שבת״.",
     ]},

    # ───────────────────────────── יום העלייה ─────────────────────────────
    {"key": "embark", "he": "ארוחת יום העלייה", "en": "Embarkation Day Lunch", "type": "pareve",
     "source": "01 Lunch.docx",
     "sections": [
         _s("סלטים ומנות קרות", "Cold Dishes & Salads", [
             _i("ירקות חתוכים (קרודיטה) עם רוטב אלף האיים וגוואקמולי",
                "Crudités with Thousand Island dressing and avocado guacamole"),
             _i("בר סלטים: שני סוגי חסה, מלפפון, עגבנייה, פלפל, בצל סגול, תירס, חומוס גרגירים, רוקט, צנונית",
                "Salad bar: 2 lettuces, cucumber, tomatoes, bell peppers, red onions, corn, chickpeas, rocket, radishes"),
             _i("סלט עגבניות ובזיליקום טרי", "Tomato and fresh basil salad"),
             _i("סלט ביצים במיונז", "Egg salad with mayonnaise"),
             _i("חמוצים", "Pickles"),
             _i("זיתים", "Olives"),
         ]),
         _s("כריכים", "Sandwiches", [
             _i("כריך סלט טונה בבגט מחיטה מלאה", "Tuna salad sandwich on whole wheat baguette"),
             _i("כריך סלט ביצים בבגט מחיטה מלאה", "Egg salad sandwich on whole wheat baguette"),
             _i("כריך סלמון מעושן בלחמנייה מחיטה מלאה", "Smoked salmon sandwich on whole wheat roll"),
         ]),
         _s("מנות חמות", "Hot Food", [
             _i("ספגטי ברוטב עגבניות שרי", "Spaghetti with cherry tomato sauce"),
             _i("דג בקלה צלוי עם ירקות", "Broiled cod with vegetables"),
             _i("תפוחי אדמה מבושלים", "Boiled potatoes"),
         ]),
         _s("לחם", "Bread", [
             _i("לחמניות", "Bread rolls"),
             _i("פוקאצ׳ה", "Focaccia"),
         ]),
         _s("קינוחים", "Desserts", [
             _i("מבחר עוגות (3 סוגים)", "Assorted cakes (3 kinds)", F_DESSERT_SETUP),
             _i("עוגה ללא סוכר", "Sugar-free cake", F_DESSERT_SETUP),
             _i("פירות טריים – פרוסים ושלמים", "Fresh sliced and whole fruits"),
         ]),
     ],
     "notes": [
         _N_SAMPLE,
         "חריגה ממתכונת הארוחות: ארוחת צהריים במדריך היא בשרית, ואילו תפריט יום העלייה במקור הוא דגים, ביצים ופרווה – ללא בשר.",
         "במקור הוגשה הארוחה במערך הבשרי – לכן העוגות חייבות להיות פרווה.",
     ]},

    # ───────────────────────────── צהריים 1 ─────────────────────────────
    {"key": "lunch1", "he": "ארוחת צהריים – דוגמה 1", "en": "Lunch – Sample 1", "type": "meat",
     "source": "02 Lunch.docx",
     "sections": [
         _s("מנות ראשונות", "Appetizers", [
             _i("אבוקדו עם בצל צלוי", "Avocado and grilled onions"),
             _i("סלט ניסואז עם טונה מעושנת ובצל", "Niçoise salad with smoked tuna and onions", F_FISH),
         ]),
         _s("מרקים", "Soups", [
             _i("מרק מינסטרונה", "Minestrone soup"),
         ]),
         _s("פסטה", "Pasta", [
             _i("פנה בפסטו", "Penne al pesto", F_PESTO),
             _i("ספגטי אלה נורמה (חצילים ועגבניות)", "Spaghetti alla Norma", F_NORMA),
         ]),
         _s("מנות עיקריות", "Main Courses", [
             _i("שניצל עוף בציפוי פירורי לחם, עם תפוחי אדמה צלויים וגזר",
                "Breaded chicken schnitzel with roast potatoes and carrots"),
             _i("פילה סלמון אפוי, עם תפוחי אדמה צלויים ואפונה ירוקה",
                "Baked salmon fillet with roast potatoes and green peas", F_FISH),
         ]),
         _s("קינוחים", "Desserts", [
             _i("עוגת פירות", "Fruit cake", F_DESSERT),
             _i("עוגת תותים", "Strawberry cake", F_DESSERT),
             _i("עוגה ללא סוכר", "Sugar-free cake", F_DESSERT),
             _i("פירות פרוסים", "Sliced fruits"),
         ]),
     ],
     "notes": [
         _N_SAMPLE, _N_FISH_MEAT, _N_DESSERT,
         "במקור – ארוחת צהריים של יום שישי: כל המזון החם לשבת מבושל באותו יום, לפני כניסת השבת.",
     ]},

    # ───────────────────────────── צהריים 2 ─────────────────────────────
    {"key": "lunch2", "he": "ארוחת צהריים – דוגמה 2", "en": "Lunch – Sample 2", "type": "meat",
     "source": "05 Lunch FAV Day 5 MONDAY.docx",
     "sections": [
         _s("מנות ראשונות", "Appetizers", [
             _i("בופה סלטים", "Salad buffet"),
             _i("בופה נקניקים ובשרים קרים", "Cold cut buffet"),
             _i("סלט אבוקדו עם עלים ירוקים, בצל ועגבניות", "Avocado salad with greens, onions and tomatoes"),
             _i("סלט עוף עם ירקות", "Chicken salad with vegetables"),
         ]),
         _s("מרקים", "Soups", [
             _i("מרק פול", "Broad bean soup"),
         ]),
         _s("פסטה", "Pasta", [
             _i("ריגטוני פרימוורה (ירקות)", "Rigatoni primavera"),
             _i("פרפלה ברגו טונה", "Farfalle al ragù di tonno", F_FISH),
         ]),
         _s("מנות עיקריות", "Main Courses", [
             _i("פילה בקלה צלוי בתנור ברוטב שמן זית", "Oven-roast cod fillet with olive oil sauce", F_FISH),
             _i("חזה עוף על הגריל", "Grilled chicken breast"),
             _i("בשר בקר בבישול ארוך ברוטב יין אדום", "Braised beef in red wine sauce"),
         ]),
         _s("תוספות", "Side Dishes", [
             _i("ירקות היום: ברוקולי, כרובית, תפוחי אדמה מבושלים",
                "Vegetables of the day: broccoli, cauliflower, boiled potatoes"),
         ]),
         _s("קינוחים", "Desserts", [
             _i("עוגת קוקוס", "Coconut cake", F_DESSERT),
             _i("עוגת קרם לימון בכוס", "Lemon cream cake in a glass", F_CREAM_DESSERT),
             _i("צלחת פירות פרוסים ופירות שלמים", "Sliced fruit plate and whole fruits"),
         ]),
     ],
     "notes": [_N_SAMPLE, _N_FISH_MEAT, _N_DESSERT],
     },

    # ───────────────────────────── צהריים 3 ─────────────────────────────
    {"key": "lunch3", "he": "ארוחת צהריים – דוגמה 3", "en": "Lunch – Sample 3", "type": "meat",
     "source": "06 Lunch FAV Day 06 Tuesday.docx",
     "sections": [
         _s("מנות ראשונות", "Appetizers", [
             _i("בר סלטים עם שני רטבים", "Salad bar with 2 dressings"),
             _i("ירקות צלויים ברוטב בלסמי ובזיליקום טרי", "Grilled vegetables with balsamic dressing and fresh basil"),
             _i("טונה צלויה עם סלט שעועית ירוקה", "Grilled tuna with green bean salad", F_FISH),
         ]),
         _s("מרקים", "Soups", [
             _i("מינסטרונה ג׳נובזה", "Minestrone Genovese"),
         ]),
         _s("פסטה", "Pasta", [
             _i("לזניה עם פסטו, תפוחי אדמה, שעועית ירוקה ועגבניות (ללא חלב)",
                "Lasagna with pesto, potato, string beans and tomatoes (no milk)", F_LASAGNA_PESTO),
             _i("פנה ברגו דג חרב", "Penne with swordfish ragout", F_SWORD),
         ]),
         _s("מנות עיקריות", "Main Courses", [
             _i("פילה סלמון צלוי ברוטב סלמוריליו (לימון, שמן זית ועשבי תיבול), עם אורז בסמטי בירקות וגזר מוקפץ",
                "Roasted salmon fillet with salmoriglio sauce, vegetable basmati rice and sautéed carrots", F_FISH),
             _i("שווארמה צלויה בעשבי תיבול בפיתה, עם צ׳יפס ותוספות סלט (ללא רוטב יוגורט)",
                "Herb-roasted shawarma with pita bread, French fries and salad condiments (no yoghurt sauce)"),
         ]),
         _s("תוספות לשווארמה", "Shawarma Condiments", [
             _i("חסה קצוצה, סלט כרוב לבן, סלט כרוב אדום, בצל סגול, עגבניות ומלפפונים",
                "Shredded iceberg, white cabbage salad, red cabbage salad, red onions, tomatoes, cucumbers"),
         ]),
         _s("קינוחים", "Desserts", [
             _i("עוגת תותים (שורטקייק)", "Strawberry shortcake", F_CREAM_DESSERT),
             _i("פירות טריים פרוסים", "Fresh sliced fruit"),
             _i("פירות שלמים", "Whole fruit"),
         ]),
     ],
     "notes": [
         _N_SAMPLE, _N_FISH_MEAT, _N_DESSERT,
         "ההערות במקור ״ללא חלב״ ו״ללא רוטב יוגורט״ נכונות – להשאיר אותן בדף הייצור של המטבח.",
     ]},

    # ───────────────────────────── צהריים 4 ─────────────────────────────
    {"key": "lunch4", "he": "ארוחת צהריים – דוגמה 4", "en": "Lunch – Sample 4", "type": "meat",
     "source": "11 Lunch FAV SUNDAY LUNCH.docx",
     "sections": [
         _s("סלטים", "Salads", [
             _i("בופה סלטים: עלים ירוקים, עגבניות, צנוניות, גזר מגורר, רוקט, רדיקיו, עולש; זיתים",
                "Salad buffet: greens, tomatoes, radishes, shredded carrots, arugula, radicchio, Belgian endive; olives"),
             _i("סרדינים", "Sardines", F_FISH),
             _i("סלט ישראלי (עגבנייה, בצל סגול, מלפפון ופטרוזיליה)",
                "Israeli salad (tomato, red onion, cucumber, parsley)"),
             _i("סלט כרוב אדום", "Red cabbage salad"),
             _i("סלט ברוקולי", "Broccoli salad"),
         ]),
         _s("מרקים", "Soups", [
             _i("מרק סלק אדום עם ג׳ינג׳ר", "Red beet soup with ginger"),
         ]),
         _s("פסטה", "Pasta", [
             _i("פנה ברוטב עגבניות ובזיליקום", "Penne with tomato and basil sauce"),
             _i("ספגטי אליו אוליו ופפרונצ׳ינו (שום, שמן זית וצ׳ילי)",
                "Spaghetti aglio, olio e peperoncino"),
         ]),
         _s("מנות עיקריות", "Main Courses", [
             _i("פילה לברק ברוטב קריאולי פיקנטי", "Fillet of seabass with spicy Creole sauce", F_FISH),
             _i("סלמון אפוי בעשבי תיבול", "Baked salmon with herbs", F_FISH),
             _i("נקניקיות בקר / מרגז על הגריל", "Grilled beef sausage / merguez", F_SAUSAGE),
             _i("אגרול ירקות (ספרינג רול סיני)", "Vegetable egg roll (Chinese spring roll)", F_UNCONF),
             _i("קיש פטריות ובצל אפוי", "Baked mushroom and onion quiche", F_QUICHE),
         ]),
         _s("תוספות", "Side Dishes", [
             _i("תפוחי אדמה צלויים בעשבי תיבול", "Herb roast potatoes"),
             _i("קישואים וגזר מאודים", "Steamed zucchini and carrots"),
         ]),
         _s("קינוחים", "Desserts", [
             _i("מבחר עוגות ומאפים", "Assorted cakes and pastries", F_DESSERT),
             _i("פירות העונה פרוסים", "Sliced fruits in season"),
         ]),
     ],
     "notes": [
         _N_SAMPLE, _N_FISH_MEAT, _N_DESSERT,
         "סימני שאלה במקור ליד האגרול – המנה לא אושרה סופית; אין להגיש בלי אישור המשגיח.",
     ]},

    # ───────────────────────────── ערב 1 ─────────────────────────────
    {"key": "dinner1", "he": "ארוחת ערב – דוגמה 1", "en": "Dinner – Sample 1", "type": "meat",
     "source": "04 Dinner FAV Dinner 1 SuNDAY.docx",
     "sections": [
         _s("מנות ראשונות", "Appetizers", [
             _i("טרטר טונה עם טוסט שום ורוטב איולי", "Tuna tartare with garlic toast and aioli sauce", F_FISH),
             _i("ירקות צלויים במרינדה", "Marinated grilled vegetables"),
         ]),
         _s("מרק וסלט", "Soup & Salad", [
             _i("מרק שעועית פרנטויאנה עם ירקות", "Frantoiana bean soup with vegetables"),
             _i("מבחר סלטי גינה עם עגבניות ובצל סגול", "Assorted garden salads with tomatoes and red onions"),
         ]),
         _s("פסטה", "Pasta", [
             _i("לינגוויני ברוטב פסטו", "Linguine with pesto sauce", F_PESTO),
             _i("לזניה בולונז מוקרמת (ללא גבינה)", "Gratinated lasagne Bolognese (no cheese)", F_GRATIN),
         ]),
         _s("מנות עיקריות", "Main Courses", [
             _i("דניס שלם צלוי בתנור ברוטב לימון ופטרוזיליה, עם תפוח אדמה מבושל וירקות גינה",
                "Oven-roasted whole gilt-head bream (orata) with lemon parsley sauce, boiled potato and garden vegetables",
                F_FISH),
             _i("סטייק סינטה על הגריל עם כבד אווז מוקפץ ורוטב יין אדום, קוביות תפוחי אדמה פריכות ועגבנייה צלויה",
                "Grilled sirloin steak with sautéed foie gras, red wine sauce, crispy potato cubes and broiled tomato",
                F_SIRLOIN_FOIE),
             _i("שוק ברווז צלוי בתנור ברוטב תפוזים, קוביות תפוחי אדמה פריכות וירקות גינה",
                "Oven-roasted duck leg with orange sauce, crispy potato cubes and garden vegetables"),
         ]),
         _s("קינוחים", "Desserts", [
             _i("עוגת שוקולד חמה (לבה)", "Melting chocolate lava cake", F_DESSERT),
             _i("מוס תות", "Strawberry mousse", F_DESSERT),
             _i("פירות העונה פרוסים", "Sliced fresh fruits in season"),
         ]),
     ],
     "notes": [_N_SAMPLE, _N_FISH_MEAT, _N_DESSERT],
     },

    # ───────────────────────────── ערב 2 ─────────────────────────────
    {"key": "dinner2", "he": "ארוחת ערב – דוגמה 2", "en": "Dinner – Sample 2", "type": "meat",
     "source": "06 Dinner  FAV Dinner 6 Tuesday.docx",
     "sections": [
         _s("מנות ראשונות", "Appetizers", [
             _i("גרבלקס (סלמון כבוש) וטרטר אבוקדו", "Gravlax and avocado tartare", F_FISH),
             _i("דלעת צלויה, ביצה קשה, תפוח אדמה ובצל כבוש בחומץ",
                "Grilled pumpkin, boiled egg, potato and vinegar onions"),
         ]),
         _s("מרק וסלט", "Soup & Salad", [
             _i("מרק עגבניות עם קרוטוני בזיליקום", "Tomato soup with basil bread croutons"),
             _i("מבחר סלטי אביב ברוטב צרפתי", "Assorted spring salads with French dressing"),
         ]),
         _s("פסטה", "Pasta", [
             _i("ספגטי בולונז", "Spaghetti Bolognese"),
             _i("פנה ברוטב עגבניות שרי טריות", "Penne with fresh cherry tomato sauce"),
         ]),
         _s("מנות עיקריות", "Main Courses", [
             _i("פילה לברק בקרום עשבי תיבול עם רוטב עגבניות גס",
                "Herb-crusted seabass fillet with chunky tomato sauce", F_FISH),
             _i("עוף מקורמל בציר טבעי", "Caramelized chicken, natural jus"),
             _i("צלע עגל על הגריל בשמן עשבי תיבול", "Grilled veal chop with herb oil", F_VEAL),
         ]),
         _s("תוספות", "Side Dishes", [
             _i("תפוחי אדמה צלויים, ברוקולי ועגבנייה צלויה בעשבי תיבול",
                "Roast potatoes, broccoli and grilled herb tomato"),
         ]),
         _s("קינוחים", "Desserts", [
             _i("פרפה מנגו ברוטב תות", "Mango parfait with strawberry sauce", F_DESSERT),
             _i("טארט טאטן תפוחים עם קרמל טופי", "Apple tarte Tatin with caramel toffee", F_DESSERT),
             _i("פירות העונה פרוסים", "Fresh sliced fruits in season"),
         ]),
     ],
     "notes": [_N_SAMPLE, _N_FISH_MEAT, _N_DESSERT],
     },

    # ───────────────────────────── ערב 3 ─────────────────────────────
    {"key": "dinner3", "he": "ארוחת ערב – דוגמה 3", "en": "Dinner – Sample 3", "type": "meat",
     "source": "08 Dinner FAV Dinner 8 Thursday.docx",
     "sections": [
         _s("מנות ראשונות", "Appetizers", [
             _i("קפונטה – ירקות מבושלים עם צנוברים", "Braised caponata vegetables with pine nuts"),
             _i("לביבות דג בקלה עם רוטב איולי", "Cod fish fritters with aioli sauce", F_FISH),
         ]),
         _s("מרק וסלט", "Soup & Salad", [
             _i("מרק ירקות טריים", "Fresh vegetable soup"),
             _i("סלט ירוק ברוטב ויניגרט", "Garden green salad with vinaigrette dressing"),
         ]),
         _s("פסטה", "Pasta", [
             _i("לינגוויני ברוטב סלמון וחצילים", "Linguine with salmon and eggplant sauce", F_FISH),
             _i("סדניני בעגבניות טריות", "Sedanini pasta with fresh tomatoes"),
         ]),
         _s("מנות עיקריות", "Main Courses", [
             _i("פילה לברק אפוי בתנור ברוטב שמן זית ועשבי תיבול, עם תפוח אדמה מבושל",
                "Oven-baked seabass fillet with olive oil and herb sauce, boiled potato", F_FISH),
             _i("אסאדו בקר בציר טבעי, עם תפוחי אדמה מטוגנים", "Beef asado with natural jus, steakhouse fried potatoes"),
             _i("פילה עוף על הגריל ברוטב פלפלים, עם אורז זעפרן וירקות",
                "Grilled chicken fillet with bell pepper sauce, saffron and vegetable rice"),
         ]),
         _s("תוספות", "Side Dishes", [
             _i("כרובית מאודה וגזר", "Steamed cauliflower and carrots", F_INSECTS_CAULI),
         ]),
         _s("קינוחים", "Desserts", [
             _i("עוגת פאדג׳ שוקולד ברוטב שוקולד", "Chocolate fudge cake with chocolate sauce", F_DESSERT),
             _i("שטרודל תפוחים בבצק עלים עם רוטב וניל", "Apple strudel in puff pastry with vanilla sauce", F_DESSERT),
             _i("פירות העונה פרוסים", "Fresh sliced fruits in season"),
         ]),
     ],
     "notes": [_N_SAMPLE, _N_FISH_MEAT, _N_DESSERT],
     },

    # ───────────────────────────── ערב 4 ─────────────────────────────
    {"key": "dinner4", "he": "ארוחת ערב – דוגמה 4", "en": "Dinner – Sample 4", "type": "meat",
     "source": "12 Dinner FAV Dinner 12 Monday.docx",
     "sections": [
         _s("מנות ראשונות", "Appetizers", [
             _i("כבד אווז על הגריל על ברוסקטה", "Grilled foie gras on bruschetta", F_FOIE),
             _i("סלט ביצים עם קישואים צלויים", "Egg salad with grilled zucchini"),
         ]),
         _s("מרק וסלט", "Soup & Salad", [
             _i("מרק חומוס עם ירקות טריים", "Chickpea soup with fresh vegetables"),
             _i("סלט אביב ברוטב צרפתי", "Assorted spring salad with French dressing"),
         ]),
         _s("פסטה", "Pasta", [
             _i("ריגטוני אליו אוליו ופפרונצ׳ינו", "Rigatoni aglio, olio e peperoncino"),
             _i("לזניה ירקות ברוטב עגבניות", "Vegetable lasagne with tomato sauce", F_LASAGNA),
         ]),
         _s("מנות עיקריות", "Main Courses", [
             _i("דניס שלם צלוי עם רוטב עגבניות גס, תפוחי אדמה צלויים, גזר ועגבניות צלויות בעשבי תיבול",
                "Roasted whole orata with chunky tomato sauce, roast potatoes, carrots and grilled herb tomatoes",
                F_FISH),
             _i("סטייק אנטריקוט על הגריל ברוטב טימין, עם רטטוי וצ׳יפס",
                "Grilled entrecôte steak with thyme sauce, ratatouille vegetables and French fries"),
             _i("כרע עוף צלוי בציר טבעי, עם פירה (ללא חלב וחמאה) ורטטוי",
                "Roast chicken leg with natural jus, mashed potato (no milk or butter) and ratatouille vegetables"),
         ]),
         _s("קינוחים", "Desserts", [
             _i("מוס מנגו בכוס עם רוטב מנגו", "Mango mousse in a glass with mango sauce", F_DESSERT),
             _i("עוגת קפה", "Coffee cake", F_DESSERT),
             _i("פירות פרוסים", "Sliced fruits"),
         ]),
     ],
     "notes": [
         _N_SAMPLE, _N_FISH_MEAT, _N_DESSERT,
         "ההערה במקור ״פירה ללא חלב וחמאה״ נכונה – להשאיר אותה בדף הייצור של המטבח.",
     ]},

    # ───────────────────────────── שעת התה ─────────────────────────────
    {"key": "tea", "he": "שעת התה", "en": "Tea Time", "type": "pareve",
     "source": "TEA TIME 2025.doc",
     "sections": [
         _s("בר סלטים", "Salad Bar", [
             _i("חסה אייסברג וחסה רומית", "Iceberg and romaine lettuce"),
             _i("עלי מסקלן", "Mesclun"),
             _i("עגבניות ומלפפונים פרוסים", "Tomatoes and sliced cucumbers"),
             _i("גזר, צנוניות וצנון לבן", "Carrots, radishes and white radish"),
             _i("תירס וגרגירי חומוס", "Corn and chickpeas"),
             _i("רוטב צרפתי ורוטב איטלקי", "French and Italian dressing"),
         ]),
         _s("כריכונים", "Mini Sandwiches", [
             _i("סלמון מעושן בלחם מחיטה מלאה, עם חסה ועגבנייה",
                "Smoked salmon on whole wheat with salad and tomatoes"),
             _i("פוקאצ׳ה עם טונה במיונז", "Focaccia with tuna and mayonnaise"),
             _i("לחם שיפון עם ירקות צלויים", "Rye bread with grilled vegetables"),
         ]),
         _s("מאפים", "Pastry Buffet", [
             _i("מבחר עוגיות (6 סוגים)", "Assorted cookies (6 kinds)", F_TEA),
             _i("עוגות שיש", "Marble cakes", F_TEA),
             _i("טארט ריבה", "Jam tart", F_TEA),
         ]),
         _s("פירות", "Fruit", [
             _i("פירות פרוסים: אננס, מלון כתום, מלון דבש",
                "Sliced fruits: pineapple, cantaloupe melon, honeydew melon"),
             _i("פירות שלמים (4 סוגים)", "Whole fruits (4 kinds)"),
         ]),
     ],
     "notes": [
         _N_SAMPLE,
         "שעת התה פרווה בלבד. במקור לא צוין אם המאפים פרווה – טעון בדיקה מול הקונדיטוריה.",
         "במקור לא נזכר חלב לקפה ולתה – בשעת התה מוגש תחליף פרווה בלבד, לא חלב.",
     ]},

    # ───────────────────────────── ליל שבת ─────────────────────────────
    {"key": "shabbat_dinner", "he": "סעודת ליל שבת", "en": "Shabbat Dinner (Friday Night)", "type": "meat",
     "source": "02 SHABBAT Dinner Friday.docx + 09 Dinner FAV Dinner 09 01 Friday.docx",
     "sections": [
         _s("על השולחן", "On the Table", [
             _i("חלות על כל שולחן (עם מלח, ללא צימוקים)", "Challah breads on every table (with salt, no raisins)"),
         ]),
         _s("סלטי שבת (בכוסיות, לכל שולחן)", "Shabbat Salads (small cups, per table)", [
             _i("מטבוחה פלפלים", "Pepper matbucha"),
             _i("סלט ישראלי", "Israeli salad"),
             _i("חומוס עם גרגירים", "Hummus and chickpeas"),
             _i("סלט כרוב (קולסלאו) עם צימוקים", "Coleslaw with raisins"),
             _i("בבא גנוש", "Baba ganoush"),
             _i("חצילים צלויים", "Grilled eggplant"),
             _i("טחינה עם שמן זית", "Tahini with olive oil"),
             _i("סלט ביצים קשות במיונז", "Boiled egg salad with mayonnaise"),
             _i("סלט גרגירי חומוס", "Chickpea salad"),
             _i("סלט רטטוי קר", "Cold ratatouille salad"),
             _i("צלחת טונה מעושנת לכל שולחן", "Plate of smoked tuna per table", F_TUNA_PLATE),
         ]),
         _s("דג", "Fish", [
             _i("סלמון צלוי בסגנון מרוקאי – מבושל עם עגבניות, גרגירי חומוס ופלפלים, מעט חריף",
                "Broiled salmon Moroccan style – braised with tomato, chickpeas and bell peppers, slightly spicy",
                F_FISH_COURSE),
         ]),
         _s("מרק", "Soup", [
             _i("מרק עוף צח (קונסומה) עם אטריות", "Chicken consommé with noodles"),
         ]),
         _s("מנות עיקריות", "Main Courses", [
             _i("חזה הודו צלוי בציר טבעי", "Roasted turkey breast with natural jus"),
             _i("אסאדו בקר בבישול ארוך ברוטב יין אדום", "Braised beef asado in red wine sauce"),
             _i("בקר בורגיניון בבישול ארוך ברוטב יין אדום (חלופה מהשבת השנייה)",
                "Braised beef bourguignon in red wine sauce (alternative, second Shabbat)", F_BOURG),
         ]),
         _s("תוספות", "Side Dishes", [
             _i("תפוחי אדמה צלויים, גזר ואפונה ירוקה", "Roast potatoes, carrots and green peas"),
         ]),
         _s("קינוחים", "Desserts", [
             _i("פאי לימון", "Lemon pie", F_DESSERT),
             _i("אקלר בקרם קפה", "Éclair with coffee cream", F_CREAM_DESSERT),
             _i("טארטלט פירות", "Fruit tartlet", F_DESSERT),
             _i("תות טרי בשוקולד", "Fresh strawberry in chocolate", F_DESSERT),
             _i("בראוני שוקולד", "Chocolate brownie", F_DESSERT),
             _i("פירות פרוסים", "Sliced fruits"),
         ]),
     ],
     "notes": [
         _N_SAMPLE,
         "כל המזון החם מבושל לפני שבת.",
         "במקור נרשם הסלמון בין המנות העיקריות, יחד עם ההודו והבקר – דג ובשר אינם מוגשים באותה צלחת; הדג מוגש כמנה נפרדת, עם החלפת צלחת וסכו״ם.",
         "במקור הוגשו ההודו והבקר שניהם, ולא כבחירה. בשבת הראשונה – אסאדו; בשבת השנייה – בורגיניון.",
         "עשרת סלטי השבת הוגשו במקור גם בבופה של סעודת יום השבת.",
         _N_DESSERT,
     ]},

    # ───────────────────────────── בוקר שבת ─────────────────────────────
    {"key": "shabbat_breakfast", "he": "ארוחת בוקר של שבת", "en": "Shabbat Breakfast", "type": "dairy",
     "source": "03 Lunch FAV Sabbath LUNCH SATURDAY.docx + 10 Lunch FAV Sabbath LUNCH SATURDAY.docx (Breakfast note) + BREAKFAST SERVICE.doc",
     "sections": [
         _s("לחם ומאפים", "Bread & Pastry", [
             _i("לחם שבת", "Shabbat bread"),
             _i("קרואסונים ומאפים – נאפו לפני שבת", "Croissants and pastries – baked before Shabbat",
                F_CHALAV_SHABBAT),
         ]),
         _s("ביצים", "Eggs", [
             _i("ביצים קשות", "Boiled eggs", F_SHABBAT),
         ]),
         _s("ארוחת הבוקר הרגילה – קרה בלבד", "Regular Breakfast – Cold Items Only", [
             _i("פירות פרוסים ופירות שלמים", "Sliced and whole fruits"),
             _i("מבחר גבינות, גבינת שמנת וחמאה", "Assorted cheeses, cream cheese and butter", F_CHALAV),
             _i("יוגורט טבעי ויוגורט פירות; חלב", "Plain and fruit yoghurt; milk", F_CHALAV),
             _i("דגני בוקר, פירות יבשים ואגוזים", "Cold cereals, dried fruits and nuts"),
             _i("סלמון מעושן עם בצל וצלפים; סרדינים", "Smoked salmon with onions and capers; sardines"),
             _i("ירקות פרוסים", "Sliced vegetables"),
             _i("ריבה, דבש ומרמלדות", "Jam, honey and marmalades"),
         ]),
     ],
     "notes": [
         _N_SAMPLE,
         "בשבת אין מנות חמות בארוחת הבוקר: אין ביצים לפי הזמנה ואין מנה חמה מתחלפת.",
         "המאפים נאפים והביצים מבושלות ביום שישי, לפני כניסת השבת.",
         "במקור אין תפריט נפרד לבוקר שבת – התפריט מורכב מההערה שבתפריטי סעודת השבת ומתפריט ארוחת הבוקר הרגיל.",
     ]},

    # ───────────────────────────── קידוש ─────────────────────────────
    {"key": "kiddush", "he": "קידוש של שבת בבוקר", "en": "Shabbat Morning Kiddush", "type": "meat",
     "source": "03 Lunch FAV Sabbath LUNCH SATURDAY.docx + 10 Lunch FAV Sabbath LUNCH SATURDAY.docx (Kiddush)",
     "sections": [
         _s("בשר", "Meat", [
             _i("מגש נקניקים ובשרים קרים", "Cold cuts", F_KIDDUSH_MEAT),
             _i("כבד אווז על חסה רומית", "Foie gras on romaine lettuce", F_FOIE_FISH),
         ]),
         _s("דגים", "Fish", [
             _i("טונה מעושנת", "Smoked tuna", F_KIDDUSH_FISH),
             _i("סלמון מעושן", "Smoked salmon", F_KIDDUSH_FISH),
         ]),
         _s("נשנושים", "Snacks", [
             _i("זיתי קלמטה שחורים", "Black Kalamata olives"),
             _i("בוטנים", "Peanuts"),
             _i("צ׳יפס תפוחי אדמה", "Potato chips"),
         ]),
     ],
     "notes": [
         _N_SAMPLE,
         "במקור הוגשו הבשרים והדגים על אותו שולחן קידוש – מגשים נפרדים, כלי הגשה נפרדים וצלחות נפרדות.",
         "יין הקידוש אינו מופיע בתפריט המקור; היין נפתח ונמזג רק בידי המשגיח או האחראי היהודי מטעם הקבוצה.",
     ]},

    # ───────────────────────────── סעודת יום השבת ─────────────────────────────
    {"key": "shabbat_lunch", "he": "סעודת יום השבת", "en": "Shabbat Lunch", "type": "meat",
     "source": "03 Lunch FAV Sabbath LUNCH SATURDAY.docx + 10 Lunch FAV Sabbath LUNCH SATURDAY.docx",
     "sections": [
         _s("לחם", "Bread", [
             _i("חלות ומבחר לחמניות", "Challah bread and assorted bread rolls"),
             _i("פוקאצ׳ה ולחם שטוח", "Focaccia and flat bread"),
         ]),
         _s("סלטים ומנות קרות", "Salads & Cold Dishes", [
             _i("בופה סלטים: עלים ירוקים, עגבניות, צנוניות, גזר מגורר, רוקט, רדיקיו, עולש",
                "Salad buffet: greens, tomatoes, radishes, shredded carrots, arugula, radicchio, Belgian endive"),
             _i("מטבוחה פלפלים", "Pepper matbucha"),
             _i("סלט ישראלי", "Israeli salad"),
             _i("חומוס עם גרגירים", "Hummus and chickpeas"),
             _i("סלט כרוב (קולסלאו) עם צימוקים", "Coleslaw with raisins"),
             _i("בבא גנוש", "Baba ganoush"),
             _i("חצילים צלויים", "Grilled eggplant"),
             _i("טחינה עם שמן זית", "Tahini with olive oil"),
             _i("סלט ביצים קשות במיונז", "Boiled egg salad with mayonnaise"),
             _i("סלט גרגירי חומוס", "Chickpea salad"),
             _i("סלט רטטוי קר", "Cold ratatouille salad"),
             _i("סלט תפוחי אדמה גרמני", "German potato salad", F_WORDING),
             _i("זיתים ירוקים ושחורים", "Green and black olives"),
             _i("קטשופ, חרדל ומיונז", "Ketchup, mustard and mayonnaise"),
             _i("מרגרינה", "Margarine"),
         ]),
         _s("דגים קרים", "Cold Fish", [
             _i("סלמון מעושן וטונה מעושנת", "Smoked salmon and smoked tuna", F_FISH),
             _i("סלט טונה עם בצל ופלפלים", "Tuna salad with onions and bell peppers", F_FISH),
         ]),
         _s("בשרים קרים", "Cold Meat", [
             _i("מבחר בשרים קרים", "Assorted cold meat selection"),
             _i("סלט עוף עם חסה, מלפפון, ג׳ינג׳ר ורוטב שומשום",
                "Chicken salad with lettuce, cucumber, ginger and sesame dressing"),
         ]),
         _s("מנות חמות", "Hot Dishes", [
             _i("דג בקלה אפוי בתנור", "Oven-baked cod fish", F_SHABBAT_HOT_FISH),
             _i("כרעי עוף צלויים", "Roasted chicken leg", F_SHABBAT_HOT),
             _i("חמין (צ׳ולנט) – בשר בקר / שריר עם שעועית", "Cholent – beef / beef shank with beans",
                F_SHABBAT_HOT),
         ]),
         _s("תוספות", "Side Dishes", [
             _i("אורז לבן", "White rice", F_SHABBAT_HOT),
             _i("גזר עם שקדים ופלפלים", "Carrots with almonds and bell peppers", F_SHABBAT_HOT),
         ]),
         _s("קינוחים", "Desserts", [
             _i("בופה קינוחים – מבחר עוגות ומאפים", "Dessert buffet – assorted cakes and pastries", F_DESSERT),
             _i("פירות העונה פרוסים", "Fresh sliced fruits in season"),
         ]),
     ],
     "notes": [
         _N_SAMPLE,
         "כל המזון החם מבושל לפני שבת. במקור נכתב ״חימום חוזר״ בלי לפרט את אופן החימום – אופן החימום בשבת נקבע לפי הוראת הרב האחראי.",
         "במקור הוצבו הדגים (בקלה, סלמון, טונה) בבופה לצד העוף, החמין והבשרים הקרים – להפריד בבופה, בכלי הגשה נפרדים.",
         "סלט העוף במקור הוכן מהעוף של ליל שבת.",
         _N_DESSERT,
     ]},

    # ───────────────────────────── סעודה שלישית ─────────────────────────────
    {"key": "seudah_shlishit", "he": "סעודה שלישית", "en": "Seudah Shlishit (Third Shabbat Meal)", "type": "pareve",
     "source": "standard",
     "sections": [
         _s("לחם", "Bread", [
             _i("חלות או לחמניות – למקיימים סעודה שלישית בפת",
                "Challah or bread rolls – for those who hold seudah shlishit with bread"),
         ]),
         _s("בר סלטים", "Salad Bar", [
             _i("חסה אייסברג, חסה רומית ועלי מסקלן", "Iceberg, romaine and mesclun"),
             _i("עגבניות ומלפפונים פרוסים", "Tomatoes and sliced cucumbers"),
             _i("גזר, צנוניות וצנון לבן", "Carrots, radishes and white radish"),
             _i("תירס וגרגירי חומוס", "Corn and chickpeas"),
             _i("רוטב צרפתי ורוטב איטלקי", "French and Italian dressing"),
         ]),
         _s("כריכונים", "Mini Sandwiches", [
             _i("סלמון מעושן בלחם מחיטה מלאה, עם חסה ועגבנייה",
                "Smoked salmon on whole wheat with salad and tomatoes"),
             _i("פוקאצ׳ה עם טונה במיונז", "Focaccia with tuna and mayonnaise"),
             _i("לחם שיפון עם ירקות צלויים", "Rye bread with grilled vegetables", F_SHABBAT),
         ]),
         _s("מאפים", "Pastry Buffet", [
             _i("מבחר עוגיות", "Assorted cookies", F_TEA_SHABBAT),
             _i("עוגות שיש", "Marble cakes", F_TEA_SHABBAT),
             _i("טארט ריבה", "Jam tart", F_TEA_SHABBAT),
         ]),
         _s("פירות", "Fruit", [
             _i("פירות פרוסים: אננס, מלון כתום, מלון דבש",
                "Sliced fruits: pineapple, cantaloupe melon, honeydew melon"),
             _i("פירות שלמים", "Whole fruits"),
         ]),
     ],
     "notes": [
         "אין תפריט מקור לסעודה שלישית. התקן: מתכונת שעת התה (פרווה בלבד), בתוספת לחם או חלות למקיימים סעודה שלישית בפת.",
         "כל האפייה והבישול (מאפים, ירקות צלויים, לחם) – לפני שבת.",
         "אין להוסיף מנות מעבר למתכונת זו בלי תיאום מראש עם המשגיח.",
     ]},

    # ───────────────────────────── פיצה במוצאי שבת ─────────────────────────────
    {"key": "pizza", "he": "ארוחת פיצה במוצאי שבת", "en": "Saturday-Night Dairy Pizza Dinner", "type": "dairy",
     "source": "05 Dinner FAV Dinner Monday.docx + 03 Dinner FAV SATURDAY -.doc + 10 Dinner FAV Dinner 10 Saturday.doc",
     "sections": [
         _s("מנות ראשונות", "Appetizers", [
             _i("בופה סלטים עם שני רטבים", "Salad buffet with 2 dressings"),
             _i("מוצרלה ועגבניות עם בזיליקום טרי ושמן זית",
                "Mozzarella and tomato with fresh basil and olive oil", F_CHALAV),
             _i("מוצרלה די בופלה על קולי עגבניות", "Mozzarella di bufala on tomato coulis", F_CHALAV),
             _i("סלט יווני עם גבינת פטה וזיתי קלמטה", "Greek salad with feta cheese and Kalamata olives", F_CHALAV),
         ]),
         _s("מרק וסלט", "Soup & Salad", [
             _i("גספצ׳ו בסגנון אנדלוסי", "Gazpacho Andalusian style"),
             _i("מבחר סלטי גינה עם עגבניות ובצל סגול", "Assorted garden salads with tomatoes and red onions"),
         ]),
         _s("פיצות", "Pizza", [
             _i("פיצה מרגריטה", "Pizza Margherita", F_CHALAV),
             _i("פיצה עם גבינה כחולה", "Pizza with blue cheese", F_BLUE),
             _i("פיצה פטריות ופלפלים", "Pizza with mushrooms and bell peppers", F_CHALAV),
             _i("פיצה ירקות", "Pizza with vegetables", F_CHALAV),
         ]),
         _s("פסטה ודגים", "Pasta & Fish", [
             _i("סלט פסטה קר עם טונה, פלפלים, שמן זית, חומץ ונענע",
                "Cold pasta salad with tuna, bell peppers, olive oil, vinegar and mint", F_FISH_DAIRY),
             _i("דג גורנר אדום מטוגן בביצה, עם רוטב איולי וסלט עלים צעירים במרינדה",
                "Egg-fried red gurnard with aioli sauce and marinated baby salad", F_GURNARD),
             _i("שרימפס מטוגנים בטמפורה (סומן 'kosher' במקור)",
                "Tempura fried shrimps (marked 'kosher' in the original)", F_SHRIMP),
         ]),
         _s("קינוחים", "Desserts", [
             _i("מילפיי עם קרם יוגורט ופירות טריים", "Millefeuille with yoghurt cream and fresh fruits", F_CHALAV),
             _i("טירמיסו", "Tiramisu", F_TIRAMISU),
             _i("פירות העונה פרוסים", "Sliced fresh fruits in season"),
         ]),
     ],
     "notes": [
         _N_SAMPLE,
         "ארוחה חלבית – מערך חלבי מלא: כלים, משטחים, תנורים ועמדות הגשה חלביים בלבד. כל מוצרי החלב – חלב ישראל בלבד.",
         "התפריט מאחד שלושה מקורות: ערב פיצה (שהתקיים במקור באמצע השבוע) ושתי ארוחות חלביות קרות של מוצאי שבת.",
         "ארוחת ערב חלבית באמצע השבוע היא חריגה ממתכונת הארוחות וטעונה החלטה מראש.",
         "במקור הופיעה מנת ״שרימפס (kosher)״ באחת מארוחות מוצאי השבת – שרימפס אינו כשר. המנה מובאת כאן רק כדי להתריע; אין להגישה.",
         "דגים עם גבינות באותה ארוחה – יש הנמנעים; לפי הוראת הרב האחראי.",
         "במוצאי שבת מדליקים תנורים ומתחילים לאפות ולבשל רק לאחר צאת השבת.",
         "בתפריט המקור של מוצאי השבת השנייה נשארה כותרת של הארוחה מהשבוע הקודם – תקלת בקרת מסמכים; לבדוק כל תפריט מול היום שלו.",
     ]},

    # ───────────────────────────── ערב גריל ─────────────────────────────
    {"key": "grill", "he": "ערב גריל", "en": "BBQ Grill Night", "type": "meat",
     "source": "03 Dinner FAV SATURDAY.doc",
     "sections": [
         _s("מהגריל", "From the Grill", [
             _i("המבורגר בלחמנייה", "Hamburgers in hamburger buns"),
             _i("נקניקיות טלה", "Lamb sausages", F_SAUSAGE),
             _i("עוף על הגריל", "Grilled chicken"),
             _i("פרגיות במרינדה", "Marinated chicken thighs"),
             _i("עוף ברוטב ברביקיו", "BBQ chicken"),
             _i("בצל מוקפץ", "Sautéed onions"),
         ]),
         _s("תוספות", "Side Dishes", [
             _i("אורז מוקפץ בסגנון קנטונזי", "Cantonese fried rice"),
             _i("תפוחי אדמה אפויים בקליפתם", "Jacket potatoes"),
             _i("שיפודי ירקות על הגריל", "Grilled vegetable skewers"),
             _i("צ׳יפס בטטה ביתי", "Homemade sweet potato fries"),
             _i("ירקות טריים – קישואים וגזר", "Fresh vegetables – zucchini and carrots"),
         ]),
         _s("סלטים ותוספות קרות", "Salads & Condiments", [
             _i("בר סלטים טריים (3 סוגים, 3 רטבים)", "Fresh salad bar (3 kinds, 3 dressings)"),
             _i("סלט כרוב (קולסלאו)", "Coleslaw"),
             _i("זיתים וחמוצים", "Olives and pickles"),
             _i("בצל פרוס, עגבניות פרוסות וחסה", "Sliced onions, sliced tomatoes and iceberg lettuce"),
             _i("קטשופ, חרדל ומיונז", "Ketchup, mustard and mayonnaise"),
         ]),
         _s("לחם", "Bread", [
             _i("בגט צרפתי", "French baguette"),
             _i("פוקאצ׳ה בשני סוגים: בצל ועגבניות; שמן זית ושום",
                "Focaccia (2 kinds): onion and tomato; olive oil and garlic"),
         ]),
         _s("קינוחים", "Desserts", [
             _i("פירות טריים: אננס, מלון דבש, מלון כתום, אבטיח", "Fresh fruits: pineapple, honeydew, cantaloupe, watermelon"),
             _i("ענבים ירוקים ושחורים", "Green and black grapes"),
             _i("מבחר פירות יער טריים", "Assorted fresh berries", F_INSECTS_BERRIES),
             _i("קיווי ותפוז פרוס", "Kiwi and sliced orange"),
             _i("מבחר עוגות ועוגיות", "Assorted cakes and cookies", F_DESSERT),
         ]),
     ],
     "notes": [
         _N_SAMPLE,
         "במקור התקיים ערב הגריל במוצאי שבת: הדלקת הגריל והתנורים, הצלייה והאפייה – רק לאחר צאת השבת. במקור אין התאמה בין שעת תחילת הערב לשעת הדלקת התנורים – ליישב מראש מול השף הראשי.",
         "במקור הוכנו ביום שישי בצק הפוקאצ׳ה, לחמניות ההמבורגר וסלט הכרוב; הפוקאצ׳ה נאפתה לאחר צאת השבת.",
         "לאותו ערב קיימים במקור שני תפריטים – גריל בשרי וארוחה חלבית קרה. לא ברור מה הוגש בפועל; לכל ערב נקבע תפריט אחד בלבד, מראש.",
         _N_DESSERT,
     ]},

    # ───────────────────────────── ילדים ─────────────────────────────
    {"key": "kids", "he": "תפריט ילדים", "en": "Kids' Menu", "type": "",
     "source": "missing",
     "items": [],
     "sections": [],
     "notes": [
         "לא סופק תפריט ילדים במסמכי המקור – יש להשלים.",
         "עד להשלמה: מנות לילדים מוגשות מתוך תפריט הארוחה, באותו סוג ארוחה (בשרי / חלבי / פרווה).",
     ]},

    # ───────────────────────────── מנות מיוחדות ─────────────────────────────
    {"key": "special", "he": "מנות מיוחדות", "en": "Special Meals", "type": "",
     "source": "missing",
     "items": [],
     "sections": [],
     "notes": [
         "אין תפריט מקור למנות מיוחדות.",
         "אלרגיות ותזונה מיוחדת – כל מקרה לגופו, מאספקת האונייה או מבחוץ, לפי אישור הרב האחראי.",
     ]},
]


# ───────────────────────── התקן המחייב (להבדיל מהתפריטים לדוגמה) ─────────────────────────
STANDARD = [
    "ארוחת בוקר – חלבית או פרווה.",
    "ארוחת צהריים וארוחת ערב – בשריות.",
    "שעת התה – פרווה בלבד, כולל המאפים ותחליף החלב לקפה.",
    "קינוחים בארוחה בשרית – פרווה בלבד.",
    "מוצרי חלב – חלב ישראל בלבד.",
    "דג ובשר – בישול נפרד, הגשה בצלחות ובמגשים נפרדים, והפרדה בבופה.",
    "כל מוצר וכל חומר גלם – רק בהכשר שאישר הרב האחראי להפלגה.",
    "בשבת – כל המזון החם מבושל לפני שבת.",
    "ארוחת הפיצה במוצאי שבת – חלבית, במערך חלבי מלא.",
    "ארוחת ערב חלבית באמצע השבוע – חריגה ממתכונת הארוחות; טעונה החלטה מראש.",
    "אלרגיות ותזונה מיוחדת – כל מקרה לגופו, לפי אישור הרב האחראי.",
    "התפריטים בנספח הם דוגמה בלבד: כל תפריט נבדק מראש מול התקן, וכל מנה מסומנת מתבררת לפני ההגשה.",
]


# ───────────────────────── סיכום ההערות – מהחמור אל הקל ─────────────────────────
def _build_flag_summary():
    rows = []
    order = 0
    for menu in MENUS:
        for section in menu["sections"]:
            for item in section["items"]:
                if item["flag"]:
                    rows.append((_SEVERITY.get(item["flag"], 10), order, {
                        "menu": menu["he"],
                        "item_en": item["en"],
                        "item_he": item["he"],
                        "flag": item["flag"],
                        "severity": _SEVERITY.get(item["flag"], 10),
                    }))
                    order += 1
    rows.sort(key=lambda r: (r[0], r[1]))
    return [r[2] for r in rows]


FLAG_SUMMARY = _build_flag_summary()
