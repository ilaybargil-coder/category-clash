"""Regression tests for human-reviewed continuous curation batches."""

from app.game.validator import AnswerStatus, RoundValidator, build_question_index
from app.question_bank_continuous import (
    CURATED_ANSWER_ADDITIONS,
    CURATION_RESEARCH_TRAIL,
    CURATION_SOURCES,
)
from app.seed import QUESTIONS


def _validator(question_text: str, *, fuzzy_enabled: bool = True) -> RoundValidator:
    question = next(question for question in QUESTIONS if question["text"] == question_text)
    return RoundValidator(
        build_question_index(
            [
                (answer_id, canonical, group, aliases)
                for answer_id, (canonical, aliases, group) in enumerate(
                    question["answers"], start=1
                )
            ]
        ),
        fuzzy_enabled=fuzzy_enabled,
    )


def test_every_continuously_curated_question_has_sources():
    assert set(CURATED_ANSWER_ADDITIONS) <= set(CURATION_SOURCES)
    assert all(CURATION_SOURCES[question] for question in CURATED_ANSWER_ADDITIONS)


def test_every_continuously_added_canonical_has_a_research_record():
    assert set(CURATED_ANSWER_ADDITIONS) - {"כתבו שמות של קינוחים"} <= set(CURATION_RESEARCH_TRAIL)
    for question, additions in CURATED_ANSWER_ADDITIONS.items():
        if question == "כתבו שמות של קינוחים":
            continue
        records = CURATION_RESEARCH_TRAIL[question]
        recorded = {record["target_canonical"] for record in records}
        assert {canonical for canonical, _aliases, _group in additions} <= recorded
        assert all(
            record["source_url"].startswith("https://")
            and record["retrieved_on"]
            and record["reason"]
            for record in records
        )


def test_mille_feuille_spellings_are_accepted():
    for submitted in ("מילפיי", "מילפה", "מיל פיי", "קרמשניט"):
        result = _validator("כתבו שמות של קינוחים").check(submitted)
        assert result.status == AnswerStatus.VALID
        assert result.entry is not None
        assert result.entry.canonical == "מילפיי"


def test_croissant_and_common_misspellings_are_accepted():
    for submitted in ("קרואסון", "קוראסון", "קרוסון"):
        result = _validator("כתבו שמות של קינוחים").check(submitted)
        assert result.status == AnswerStatus.VALID
        assert result.entry is not None
        assert result.entry.canonical == "קרואסון"


def test_unique_prefix_completion_stays_question_scoped():
    result = _validator("כתבו שמות של קינוחים", fuzzy_enabled=False).check("מילפ")
    assert result.status == AnswerStatus.VALID
    assert result.entry is not None
    assert result.entry.canonical == "מילפיי"


def test_new_israeli_standup_names_and_english_variants_are_accepted():
    for submitted, canonical in (
        ("אסף מור יוסף", "אסף מור יוסף"),
        ("Asaf Mor Yosef", "אסף מור יוסף"),
        ("אלכסנדרה הלוי", "אלכסנדרה הלוי"),
        ("Alexandra HaLevy", "אלכסנדרה הלוי"),
        ("מרינה אקילוב", "מרינה אקילוב"),
    ):
        result = _validator("כתבו שמות של סטנדאפיסטים ישראליים").check(submitted)
        assert result.status == AnswerStatus.VALID
        assert result.entry is not None
        assert result.entry.canonical == canonical


def test_newly_curated_israeli_standup_names_are_accepted():
    for submitted, canonical in (
        ("אודי כגן", "אודי כגן"),
        ("Udi Kagan", "אודי כגן"),
        ("תמיר בר", "תמיר בר"),
        ("דניאל חן", "דניאל חן"),
        ("ניקי גולדשטיין", "ניקי גולדשטיין"),
        ("מיקי גבע", "מיקי גבע"),
        ("ליעוז כהן", "ליעוז כהן"),
        ("לירית בלבן", "לירית בלבן"),
    ):
        result = _validator("כתבו שמות של סטנדאפיסטים ישראליים").check(submitted)
        assert result.status == AnswerStatus.VALID
        assert result.entry is not None
        assert result.entry.canonical == canonical


def test_newly_curated_quick_service_chains_and_aliases_are_accepted():
    for submitted, canonical in (
        ("פיירהאוס סאבס", "פיירהאוס סאבס"),
        ("Firehouse Subs", "פיירהאוס סאבס"),
        ("ג'ימי ג'ונס", "ג'ימי ג'ונס"),
        ("Jimmy Johns", "ג'ימי ג'ונס"),
        ("באפלו וויילד ווינגס", "באפלו וויילד ווינגס"),
        ("Buffalo Wild Wings", "באפלו וויילד ווינגס"),
        ("אנטי אן'ס", "אנטי אן'ס"),
        ("Auntie Annes", "אנטי אן'ס"),
        ("קרבל", "קרבל"),
        ("Carvel", "קרבל"),
        ("ג'מבה", "ג'מבה"),
        ("Jamba", "ג'מבה"),
    ):
        result = _validator("כתבו שמות של רשתות מזון מהיר").check(submitted)
        assert result.status == AnswerStatus.VALID
        assert result.entry is not None
        assert result.entry.canonical == canonical


def test_new_beach_gear_and_common_variants_are_accepted():
    for submitted, canonical in (
        ("עגלת חוף", "עגלת חוף"),
        ("עגלת ים", "עגלת חוף"),
        ("נעלי ים", "נעלי מים"),
        ("ספריי נגד יתושים", "דוחה יתושים"),
        ("בקבוק רב פעמי", "מים"),
    ):
        result = _validator("כתבו דברים שלוקחים לים").check(submitted)
        assert result.status == AnswerStatus.VALID
        assert result.entry is not None
        assert result.entry.canonical == canonical
