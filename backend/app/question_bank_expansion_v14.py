"""Source-curated Israeli actor category for expansion batch V14.

Every answer uses the ``(canonical, aliases, semantic_group)`` contract.
Canonicals are familiar Hebrew forms, and aliases are genuine commonly typed
forms such as the actor's Latin-script name.
"""

from __future__ import annotations

import unicodedata

AnswerTuple = tuple[str, list[str], None]


def _normalize(form: str) -> str:
    """Normalize a form for ownership and collision checks."""
    normalized = unicodedata.normalize("NFKC", form).casefold()
    return "".join(character for character in normalized if character.isalnum())


def _answers(catalog: str) -> list[AnswerTuple]:
    """Turn a compact bilingual catalog into validated answer tuples."""
    answers: list[AnswerTuple] = []
    owners: dict[str, str] = {}
    for raw_line in catalog.strip().splitlines():
        canonical, separator, original = raw_line.strip().partition("|")
        if not separator or not canonical or not original:
            raise ValueError(f"Invalid V14 catalog row: {raw_line!r}")
        aliases = [original]
        forms = [canonical, *aliases]
        normalized_forms = [_normalize(form) for form in forms]
        if any(not form for form in normalized_forms):
            raise ValueError(f"Empty normalized V14 form for {canonical!r}")
        if len(set(normalized_forms)) != len(forms):
            raise ValueError(f"Duplicate V14 form for {canonical!r}")
        for form, normalized in zip(forms, normalized_forms, strict=True):
            previous = owners.get(normalized)
            if previous is not None and previous != canonical:
                raise ValueError(
                    f"V14 form collision: {form!r} belongs to {canonical!r} and {previous!r}"
                )
            owners[normalized] = canonical
        answers.append((canonical, aliases, None))
    return answers


ISRAELI_ACTORS = """
גל גדות|Gal Gadot
נטלי פורטמן|Natalie Portman
חיים טופול|Chaim Topol
שירה האס|Shira Haas
איילת זורר|Ayelet Zurer
ליאור רז|Lior Raz
ששון גבאי|Sasson Gabai
אסי דיין|Assi Dayan
משה איבגי|Moshe Ivgy
גילה אלמגור|Gila Almagor
זאב רווח|Ze'ev Revach
יהודה ברקן|Yehuda Barkan
יוסף שילוח|Yosef Shiloach
שמואל רודנסקי|Shmuel Rodensky
עודד תאומי|Oded Teomi
חנה מרון|Hanna Maron
ליא קניג|Lia Koenig
אורנה פורת|Orna Porat
מוני מושונוב|Moni Moshonov
שלמה בראבא|Shlomo Bar-Aba
דב נבון|Dov Navon
קרן מור|Keren Mor
אבי קושניר|Avi Kushnir
נתן דטנר|Natan Datner
שמואל וילוז'ני|Shmuel Vilozhny
מוחמד בכרי|Mohammad Bakri
מכרם ח'ורי|Makram Khoury
סלים דאו|Salim Dau
ג'וליאנו מר|Juliano Mer-Khamis
קלרה ח'ורי|Clara Khoury
היאם עבאס|Hiam Abbass
נורמן עיסא|Norman Issa
לוסי אהריש|Lucy Aharish
ליאור אשכנזי|Lior Ashkenazi
מנשה נוי|Menashe Noy
עלמה זק|Alma Zack
תיקי דיין|Tiki Dayan
רבקה מיכאלי|Rivka Michaeli
ענת וקסמן|Anat Waxman
אורלי זילברשץ|Orly Silbersatz
שרה פון שוורצה|Sarah von Schwarze
אסי לוי|Asi Levi
רונית אלקבץ|Ronit Elkabetz
יעל אבקסיס|Yael Abecassis
דאנה איבגי|Dana Ivgy
אפרת בן צור|Efrat Ben Zur
אפרת דור|Efrat Dor
רותם סלע|Rotem Sela
רותם אבוהב|Rotem Abuhab
נועה קולר|Noa Koler
נלי תגר|Nelly Tagar
דאנה פרידר|Dana Frider
אגם רודברג|Agam Rudberg
אניה בוקשטיין|Ania Bukstein
מלי לוי|Mali Levi
יעל שרוני|Yael Sharoni
יעל גולדמן|Yael Goldman
יעל בר זוהר|Yael Bar Zohar
יעל הדר|Yael Hadar
יעל איתן|Yael Eitan
נטע ריסקין|Neta Riskin
הדס ירון|Hadas Yaron
דאנה מודן|Dana Modan
לירון וייסמן|Liron Weismann
הילה סעדה|Hila Saada
מגי אזרזר|Magi Azarzar
חן אמסלם|Chen Amsalem
בת חן סבג|Bat Hen Sabag
דאנה מיינרט|Dana Meinrath
ג'וי ריגר|Joy Rieger
נועה קירל|Noa Kirel
קים אור אזולאי|Kim Or Azulay
אליאנה תדהר|Eliana Tidhar
גאיה שליטא כץ|Gaya Shalita Katz
דר זוזובסקי|Dar Zuzovsky
אביב פנקס|Aviv Pinkas
ליאת הר לב|Liat Har Lev
עדי אשכנזי|Adi Ashkenazi
שני כהן|Shani Cohen
יובל שרף|Yuval Scharf
ליאת גליק|Liat Glick
מירב שירום|Meirav Shirom
אורנה בנאי|Orna Banai
עירית קפלן|Irit Kaplan
אוולין הגואל|Evelin Hagoel
ריימונד אמסלם|Reymond Amsalem
לנה אטינגר|Lana Ettinger
דינה סנדרסון|Dina Sanderson
מיה דגן|Mia Dagan
עינת שרוף|Einat Sarouf
מירי אלוני|Miri Aloni
מיכל ינאי|Michal Yannai
גיא לואל|Guy Loel
גיא זוארץ|Guy Zu-Aretz
אקי אבני|Aki Avni
עודד לאופולד|Oded Leopold
עוז זהבי|Oz Zehavi
יהודה לוי|Yehuda Levi
רן דנקר|Ran Danker
עפר שכטר|Ofer Shechter
אושרי כהן|Oshri Cohen
צחי הלוי|Tsahi Halevi
תומר קאפון|Tomer Capone
דורון בן דוד|Doron Ben-David
איתי תורג'מן|Itay Turgeman
מיכאל אלוני|Michael Aloni
עמוס תמם|Amos Tamam
מאור שוויצר|Maor Schwitzer
דין מירושניקוב|Dean Miroshnikov
ישראל אטיאס|Israel Atias
עופר חיון|Ofer Hayoun
אורי פפר|Uri Pepper
יחזקאל לזרוב|Yehezkel Lazarov
דרור קרן|Dror Keren
אבי גרייניק|Avi Grainik
אבי דנגור|Avi Dangur
יניב ביטון|Yaniv Biton
אלי פיניש|Eli Finish
מריאנו אידלמן|Mariano Idelman
טל פרידמן|Tal Friedman
אייל קיציס|Eyal Kitzis
ערן זרחוביץ'|Eran Zarachowicz
יובל סמו|Yuval Semo
אסי כהן|Assi Cohen
מאור כהן|Maor Cohen
אדיר מילר|Adir Miller
שלום אסייג|Shalom Assayag
ליאור כלפון|Lior Halfon
ישראל קטורזה|Israel Katorza
ציון ברוך|Zion Baruch
שלום מיכאלשווילי|Shalom Michaelshwilli
אסי ישראלוף|Assi Israelof
קובי מימון|Kobi Maimon
אבי נוסבאום|Avi Nussbaum
רמי הויברגר|Rami Heuberger
דביר בנדק|Dvir Bendek
אלון אבוטבול|Alon Aboutboul
שמיל בן ארי|Shmil Ben Ari
איציק כהן|Itzik Cohen
אריה צ'רנר|Aryeh Cherner
נסים גרמה|Nissim Garame
מיקי לאון|Mickey Leon
מוריס כהן|Moris Cohen
נבו קמחי|Nevo Kimchi
רועי אסף|Roy Assaf
"""


NEW_QUESTIONS_V14: list[dict[str, str | list[AnswerTuple]]] = [
    {
        "text": "כתבו שמות של שחקנים ושחקניות ישראלים",
        "answers": _answers(ISRAELI_ACTORS),
    },
]


QUESTION_SOURCES_V14: dict[str, list[str]] = {
    "כתבו שמות של שחקנים ושחקניות ישראלים": [
        "https://www.imdb.com/search/name/?birth_place=Israel",
        "https://www.israelacademy.co.il/",
    ],
}


def _policy(
    includes: str,
    excludes: list[str],
    granularity: str,
    curation_sources: list[str],
) -> dict[str, str | list[str]]:
    return {
        "includes": includes,
        "excludes": excludes,
        "granularity": granularity,
        "curation_sources": curation_sources,
        "time_and_place": "Israeli popular culture through 2026.",
        "language": "Familiar Hebrew forms plus genuine commonly typed Latin-script names.",
    }


QUESTION_POLICIES_V14: dict[str, dict[str, str | list[str]]] = {
    question: _policy(
        "Real, reasonably well-known Israeli actors and actresses.",
        [
            "אדם שאינו שחקן או שחקנית",
            "אדם שאינו ישראלי",
            "דמות בדיונית או שם מומצא",
            "כפילויות וכתיבים שגויים שאינם מזוהים",
        ],
        "Each distinct real Israeli actor or actress scores once.",
        QUESTION_SOURCES_V14[question],
    )
    for question in QUESTION_SOURCES_V14
}

# Compatibility with expansion modules that expose the generic source name.
CURATION_SOURCES = QUESTION_SOURCES_V14
