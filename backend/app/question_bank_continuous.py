"""Human-reviewed additions produced by the continuous curator workflow.

This module is intentionally declarative. Recurring agents may propose edits to
it in a draft pull request, but production is updated only after tests and a
human-reviewed merge. Answer resolution remains scoped to the current question.
"""

from __future__ import annotations

CURATED_ANSWER_ADDITIONS: dict[str, list[tuple[str, list[str], str | None]]] = {
    "כתבו שמות של קינוחים": [
        (
            "מילפיי",
            [
                "מיל פיי",
                "מיל-פיי",
                "מילפה",
                "נפוליאון",
                "עוגת נפוליאון",
                "קרמשניט",
            ],
            None,
        ),
        ("קרואסון", ["קוראסון", "קרוסון", "קרואסונים", "croissant"], None),
        ("פנה קוטה", ["פנקוטה", "פנה-קוטה", "panna cotta"], None),
        ("קרם קרמל", ["פלאן", "פלן", "flan"], None),
        ("טארט טאטן", ["טאטן", "טארט טאטן תפוחים"], "pie"),
        ("פסטל דה נאטה", ["פסטל נאטה", "טארט פורטוגזי"], None),
        ("קנולי", ["קנולו", "קאנולי", "cannoli"], None),
        ("ספוליאטלה", ["ספולייטלה", "sfogliatella"], None),
        ("קיורטוש", ["קורטוש", "עוגת ארובה", "צ'ימני קייק"], None),
        ("קרונאט", ["קרונאטס", "cronut"], None),
        ("קאפקייק", ["קאפקייקס", "קאפ קייק", "cupcake"], "cake"),
        ("מאפין", ["מאפינס", "מופין", "muffin"], "cake"),
        ("דניש", ["מאפה דני", "danish"], None),
        (
            "שבלול קינמון",
            ["סינבון", "רול קינמון", "סינמון רול", "cinnamon roll"],
            None,
        ),
        ("עוגת אופרה", ["אופרה"], "cake"),
        ("עוגת היער השחור", ["יער שחור", "בלאק פורסט"], "cake"),
        ("רד ולווט", ["עוגת רד ולווט", "עוגת קטיפה אדומה"], "cake"),
        ("עוגת סאקר", ["סאכר טורטה", "זאכר טורטה", "Sachertorte"], "cake"),
        ("עוגת גבינה באסקית", ["צ'יזקייק באסקי"], "cheesecake"),
        ("עוגת גבינה פירורים", ["עוגת פירורים"], "cheesecake"),
        ("עוגת שיש", [], "cake"),
        ("עוגת מוס", [], "cake"),
        ("עוגת קרפים", ["קרפ קייק"], "cake"),
        ("עוגת קוקוס", [], "cake"),
        ("עוגת לימון", [], "cake"),
        ("טארטלט", ["מיני טארט"], "pie"),
        ("פאי דלעת", [], "pie"),
        ("פאי אוכמניות", [], "pie"),
        ("פאי דובדבנים", [], "pie"),
        ("קובלר", ["קובלר פירות"], None),
        ("קרם קטלאן", ["קרמה קטלאנה", "crema catalana"], None),
        ("זביונה", ["סבאיונה", "זבאיונה", "zabaglione"], None),
        ("קרפ סוזט", ["קרפ סוזט תפוזים"], None),
        ("אפוגטו", ["אפוגאטו", "affogato"], None),
        ("גרניטה", ["granita"], None),
        ("טפיוקה", ["פודינג טפיוקה"], None),
        ("פודינג צ'יה", ["צ'יה פודינג"], None),
        (
            "אורז בחלב",
            ["אורז עם חלב", "ריז בחלב", "סוטלאץ'", "סוטלאץ"],
            None,
        ),
        ("לילות ביירות", ["ליאלי לבנאן", "לילות לבנון"], None),
        ("קטאייף", ["קטאיף", "אטאייף", "עטאייף"], None),
        ("עוואמה", ["לוקמת אל קאדי", "לוקיימאת"], "fried-syrup-dessert"),
        ("זלביה", ["זלבי"], "fried-syrup-dessert"),
        ("לוקומדס", ["סופגניות יווניות"], "fried-syrup-dessert"),
        ("גולאב ג'מון", ["גולב ג'מון", "gulab jamun"], "fried-syrup-dessert"),
        ("ג'לבי", ["ג'לאבי", "jalebi"], "fried-syrup-dessert"),
        ("קולפי", ["גלידה הודית", "kulfi"], None),
        ("ראס מלאי", ["רסמלאי", "ראסמלאי", "ras malai"], None),
        ("בריגדיירו", ["בריגדירו", "brigadeiro"], None),
        ("לוקום", ["רחת לוקום", "רחת", "טורקיש דילייט"], None),
        ("פודינג לחם", ["לחם פודינג", "bread pudding"], None),
        ("סטיקי טופי פודינג", ["פודינג טופי דביק"], None),
        ("קייק פופ", ["קייק פופס", "cake pop"], "cake"),
        ("וופי פאי", ["whoopie pie"], None),
        ("סמורס", ["סמורז", "s'mores"], None),
        ("בננה ספליט", ["banana split"], None),
        ("סנדיי", ["סאנדיי", "גלידת סנדיי", "sundae"], None),
        ("מרציפן", ["מרצפן"], None),
    ],
    # Policy (2026-08-03): accept Israeli performers with an advertised stand-up
    # show.  Do not add actors or comic entertainers solely for a humorous role.
    "כתבו שמות של סטנדאפיסטים ישראליים": [
        ("אסף מור יוסף", ["Asaf Mor Yosef"], None),
        ("גיורא זינגר", ["Giora Zinger"], None),
        ("ליטל שוורץ", ["Lital Schwartz"], None),
        ("דניאל סטיופין", [], None),
        ("אורי ברויר", [], None),
        ("אלכסנדרה הלוי", ["Alexandra HaLevy"], None),
        ("דניאל כהן", [], None),
        ("רוני ששון", [], None),
        ("נופר סויסה", [], None),
        ("מוחמד נעמה", [], None),
        ("אורן זוזל", [], None),
        ("עידן בן דוד", [], None),
        ("מני מלכה", [], None),
        ("ליאור דובדבני", [], None),
        ("נחום דידי", [], None),
        ("אלדד שטרית", [], None),
        ("קארין פז", [], None),
        ("מרינה אקילוב", [], None),
        ("אודי כגן", ["Udi Kagan"], None),
        ("תמיר בר", [], None),
        ("דניאל חן", [], None),
        ("ניקי גולדשטיין", [], None),
        ("מיקי גבע", [], None),
        ("ליעוז כהן", [], None),
        ("לירית בלבן", [], None),
    ],
    # Policy (2026-11-30): accept named quick-service restaurant chains,
    # including sandwich, chicken, dessert, and wing chains. Exclude dishes,
    # one-off restaurants, and parent companies.
    "כתבו שמות של רשתות מזון מהיר": [
        ("פיירהאוס סאבס", ["Firehouse Subs"], None),
        ("ג'ימי ג'ונס", ["Jimmy John's", "Jimmy Johns"], None),
        ("באפלו וויילד ווינגס", ["Buffalo Wild Wings"], None),
        ("אנטי אן'ס", ["Auntie Anne's", "Auntie Annes"], None),
        ("קרבל", ["Carvel"], None),
        ("ג'מבה", ["Jamba"], None),
    ],
    # Policy (2026-08-03): accept portable, ordinary beach or water-safety gear.
    # Exclude fixed beach infrastructure, a general activity, and wildlife.
    "כתבו דברים שלוקחים לים": [
        ("עגלת חוף", ["עגלת ים", "beach wagon"], None),
        ("נעלי מים", ["נעלי ים", "water shoes"], None),
        ("משרוקית", ["whistle"], None),
        ("דוחה יתושים", ["ספריי נגד יתושים", "תרסיס נגד יתושים"], None),
        ("שקית רב-פעמית", ["תיק רב פעמי", "reusable bag"], None),
    ],
}


CURATED_ALIAS_ADDITIONS: dict[str, dict[str, list[str]]] = {
    "כתבו שמות של קינוחים": {
        "אקלר": ["אקלייר", "אקלרים", "eclair"],
        "מקרון": ["מקרונים", "macaron"],
        "טירמיסו": ["טירמיזו", "tiramisu"],
        "קרם ברולה": ["קרם ברוליי", "קרם ברולה צרפתי"],
        "פרופיטרול": ["פרופיטרולים", "profiterole"],
        "פבלובה": ["פבלובה אישית"],
        "שטרודל": ["שטרודל תפוחים", "אפפל שטרודל"],
        "רוגלך": ["רוגעלך", "רוגלך שוקולד"],
        "בקלאווה": ["בקלווה", "בקלוואה"],
        "כנאפה": ["קנאפה", "כנאפי"],
    },
    "כתבו דברים שלוקחים לים": {
        "מים": ["בקבוק רב פעמי"],
    },
}


CURATION_SOURCES: dict[str, list[str]] = {
    "כתבו שמות של קינוחים": [
        "https://www.britannica.com/topic/pastry",
        "https://en.wikipedia.org/wiki/List_of_desserts",
        "https://en.wikipedia.org/wiki/List_of_pastries",
    ],
    "כתבו שמות של סטנדאפיסטים ישראליים": [
        "https://live.tickchak.co.il/standup/artists",
        "https://www.comedybar.co.il/artists",
        "https://www.zappa-club.co.il/artist/stand-up/",
        "https://www.ticketmaster.co.il/performance/OOB01/001/ALL/iw",
        "https://www.standupro.co.il/shows/",
    ],
    "כתבו שמות של רשתות מזון מהיר": [
        "https://www.rbi.com/English/brands/",
        "https://apnews.com/article/subway-ceo-roark-capital-sandwiches-cc7314aa5fa531920ded22289916073d",
        "https://en.wikipedia.org/wiki/List_of_fast_food_restaurant_chains",
    ],
    "כתבו דברים שלוקחים לים": [
        "https://www.weather.gov/tae/ripcurrentawareness",
        "https://www.nps.gov/articles/protect-yourself-and-the-ocean.htm",
        "https://www.rei.com/learn/expert-advice/beach-checklist.html",
    ],
}


# Every web-researched candidate is retained with a source, date, and concise
# inclusion reason so a reviewer can re-check the curation decision.
CURATION_RESEARCH_TRAIL: dict[str, list[dict[str, str]]] = {
    "כתבו שמות של סטנדאפיסטים ישראליים": [
        {
            "target_canonical": "אסף מור יוסף",
            "source_url": "https://www.zappa-club.co.il/artist/%D7%90%D7%A1%D7%A3-%D7%9E%D7%95%D7%A8-%D7%99%D7%95%D7%A1%D7%A3/",
            "retrieved_on": "2026-08-03",
            "reason": "Zappa describes him as an Israeli stand-up comedian.",
        },
        {
            "target_canonical": "גיורא זינגר",
            "source_url": "https://www.zappa-club.co.il/artist/%D7%92%D7%99%D7%95%D7%A8%D7%90-%D7%96%D7%99%D7%A0%D7%92%D7%A8/",
            "retrieved_on": "2026-08-03",
            "reason": "Zappa biography documents his active stand-up career.",
        },
        {
            "target_canonical": "ליטל שוורץ",
            "source_url": "https://www.zappa-club.co.il/artist/%D7%9C%D7%99%D7%98%D7%9C%D7%A9%D7%95%D7%95%D7%A8%D7%A5/",
            "retrieved_on": "2026-08-03",
            "reason": "Zappa lists her current Israeli comedy performance.",
        },
        {
            "target_canonical": "דניאל סטיופין",
            "source_url": "https://www.zappa-club.co.il/artist/stand-up/",
            "retrieved_on": "2026-08-03",
            "reason": "Zappa advertises his stand-up show in its stand-up category.",
        },
        {
            "target_canonical": "אורי ברויר",
            "source_url": "https://www.zappa-club.co.il/artist/stand-up/",
            "retrieved_on": "2026-08-03",
            "reason": "Zappa advertises his stand-up show in its stand-up category.",
        },
        {
            "target_canonical": "אלכסנדרה הלוי",
            "source_url": "https://www.ticketmaster.co.il/performance/OOB01/001/ALL/iw",
            "retrieved_on": "2026-08-03",
            "reason": "Ticketmaster identifies her as an Israeli stand-up comedian.",
        },
        {
            "target_canonical": "דניאל כהן",
            "source_url": "https://www.comedybar.co.il/artists",
            "retrieved_on": "2026-08-03",
            "reason": "Comedybar lists him in its stand-up artists roster.",
        },
        {
            "target_canonical": "רוני ששון",
            "source_url": "https://www.comedybar.co.il/artists",
            "retrieved_on": "2026-08-03",
            "reason": "Comedybar lists him as a stand-up performer.",
        },
        {
            "target_canonical": "נופר סויסה",
            "source_url": "https://www.comedybar.co.il/artists",
            "retrieved_on": "2026-08-03",
            "reason": "Comedybar lists her as a stand-up performer.",
        },
        {
            "target_canonical": "מוחמד נעמה",
            "source_url": "https://www.comedybar.co.il/artists",
            "retrieved_on": "2026-08-03",
            "reason": "Comedybar lists him in its stand-up artists roster.",
        },
        {
            "target_canonical": "אורן זוזל",
            "source_url": "https://www.comedybar.co.il/artists",
            "retrieved_on": "2026-08-03",
            "reason": "Comedybar lists him as a stand-up performer.",
        },
        {
            "target_canonical": "עידן בן דוד",
            "source_url": "https://www.comedybar.co.il/artists",
            "retrieved_on": "2026-08-03",
            "reason": "Comedybar lists him in its stand-up artists roster.",
        },
        {
            "target_canonical": "מני מלכה",
            "source_url": "https://www.comedybar.co.il/artists",
            "retrieved_on": "2026-08-03",
            "reason": "Comedybar calls him a stand-up performer.",
        },
        {
            "target_canonical": "ליאור דובדבני",
            "source_url": "https://www.comedybar.co.il/artists",
            "retrieved_on": "2026-08-03",
            "reason": "Comedybar lists his stand-up appearance.",
        },
        {
            "target_canonical": "נחום דידי",
            "source_url": "https://www.comedybar.co.il/artists",
            "retrieved_on": "2026-08-03",
            "reason": "Comedybar includes his stand-up act in the roster.",
        },
        {
            "target_canonical": "אלדד שטרית",
            "source_url": "https://www.comedybar.co.il/artists",
            "retrieved_on": "2026-08-03",
            "reason": "Comedybar lists his stand-up performance.",
        },
        {
            "target_canonical": "קארין פז",
            "source_url": "https://www.comedybar.co.il/artists",
            "retrieved_on": "2026-08-03",
            "reason": "Comedybar lists her in its stand-up artists roster.",
        },
        {
            "target_canonical": "מרינה אקילוב",
            "source_url": "https://www.comedybar.co.il/artists",
            "retrieved_on": "2026-08-03",
            "reason": "Comedybar identifies her as a stand-up comedian.",
        },
        {
            "target_canonical": "אודי כגן",
            "source_url": "https://live.tickchak.co.il/standup/artists",
            "retrieved_on": "2026-11-30",
            "reason": "The current LIVE stand-up index lists him as Udi Kagan in its stand-up category.",
        },
        {
            "target_canonical": "תמיר בר",
            "source_url": "https://live.tickchak.co.il/standup/artists",
            "retrieved_on": "2026-11-30",
            "reason": "The current LIVE stand-up index lists him among its recommended active comedians.",
        },
        {
            "target_canonical": "דניאל חן",
            "source_url": "https://live.tickchak.co.il/standup/artists",
            "retrieved_on": "2026-11-30",
            "reason": "The current LIVE stand-up index lists him among its recommended active comedians.",
        },
        {
            "target_canonical": "ניקי גולדשטיין",
            "source_url": "https://live.tickchak.co.il/standup/artists",
            "retrieved_on": "2026-11-30",
            "reason": "The current LIVE stand-up index lists him among its recommended active comedians.",
        },
        {
            "target_canonical": "מיקי גבע",
            "source_url": "https://www.standupro.co.il/shows/",
            "retrieved_on": "2026-11-30",
            "reason": "The Israeli stand-up catalogue describes his stand-up and impersonation show.",
        },
        {
            "target_canonical": "ליעוז כהן",
            "source_url": "https://www.standupro.co.il/shows/",
            "retrieved_on": "2026-11-30",
            "reason": "The Israeli stand-up catalogue labels his act as stand-up.",
        },
        {
            "target_canonical": "לירית בלבן",
            "source_url": "https://www.standupro.co.il/shows/",
            "retrieved_on": "2026-11-30",
            "reason": "The Israeli stand-up catalogue describes her as a stand-up performer.",
        },
    ],
    "כתבו שמות של רשתות מזון מהיר": [
        {
            "target_canonical": "פיירהאוס סאבס",
            "source_url": "https://www.rbi.com/English/brands/",
            "retrieved_on": "2026-11-30",
            "reason": "Restaurant Brands International identifies Firehouse Subs as one of its quick-service brands.",
        },
        {
            "target_canonical": "ג'ימי ג'ונס",
            "source_url": "https://apnews.com/article/subway-ceo-roark-capital-sandwiches-cc7314aa5fa531920ded22289916073d",
            "retrieved_on": "2026-11-30",
            "reason": "AP lists Jimmy John's among the restaurant chains in Inspire Brands' portfolio.",
        },
        {
            "target_canonical": "באפלו וויילד ווינגס",
            "source_url": "https://apnews.com/article/subway-ceo-roark-capital-sandwiches-cc7314aa5fa531920ded22289916073d",
            "retrieved_on": "2026-11-30",
            "reason": "AP lists Buffalo Wild Wings among the restaurant chains in Inspire Brands' portfolio.",
        },
        {
            "target_canonical": "אנטי אן'ס",
            "source_url": "https://apnews.com/article/subway-ceo-roark-capital-sandwiches-cc7314aa5fa531920ded22289916073d",
            "retrieved_on": "2026-11-30",
            "reason": "AP lists Auntie Anne's among GoTo Foods' restaurant chains.",
        },
        {
            "target_canonical": "קרבל",
            "source_url": "https://apnews.com/article/subway-ceo-roark-capital-sandwiches-cc7314aa5fa531920ded22289916073d",
            "retrieved_on": "2026-11-30",
            "reason": "AP lists Carvel among GoTo Foods' restaurant chains.",
        },
        {
            "target_canonical": "ג'מבה",
            "source_url": "https://apnews.com/article/subway-ceo-roark-capital-sandwiches-cc7314aa5fa531920ded22289916073d",
            "retrieved_on": "2026-11-30",
            "reason": "AP lists Jamba among GoTo Foods' restaurant chains.",
        },
    ],
    "כתבו דברים שלוקחים לים": [
        {
            "target_canonical": "עגלת חוף",
            "source_url": "https://www.rei.com/learn/expert-advice/beach-checklist.html",
            "retrieved_on": "2026-08-03",
            "reason": "The broad beach checklist includes a beach wagon.",
        },
        {
            "target_canonical": "נעלי מים",
            "source_url": "https://www.rei.com/learn/expert-advice/beach-checklist.html",
            "retrieved_on": "2026-08-03",
            "reason": "The broad beach checklist includes water shoes.",
        },
        {
            "target_canonical": "משרוקית",
            "source_url": "https://www.weather.gov/media/safety/rip/beachbaysafe_guide_v3d_wave.pdf",
            "retrieved_on": "2026-08-03",
            "reason": "NOAA's beach packing guide includes a whistle.",
        },
        {
            "target_canonical": "דוחה יתושים",
            "source_url": "https://www.nps.gov/pais/learn/kidsyouth/upload/PAIS_Junior-Ranger_508.pdf",
            "retrieved_on": "2026-08-03",
            "reason": "National Park Service beach-safety guidance recommends insect repellent.",
        },
        {
            "target_canonical": "שקית רב-פעמית",
            "source_url": "https://www.weather.gov/media/safety/rip/beachbaysafe_guide_v3d_wave.pdf",
            "retrieved_on": "2026-08-03",
            "reason": "NOAA's beach packing guide includes a reusable bag.",
        },
    ],
}
