import pytest

from app.seed import QUESTIONS
from scripts.score_questions import (
    CLOSED_QUESTION_EXPECTED_SIZES,
    questions_below_threshold,
    score_questions,
)


def _synthetic_question(
    text: str,
    canonical_count: int,
    aliases_per_canonical: int,
) -> dict[str, object]:
    answers = []
    for answer_number in range(canonical_count):
        canonical = f"תשובה {answer_number:03d}"
        aliases = [
            f"חלופה {alias_number:02d} לתשובה {answer_number:03d}"
            for alias_number in range(aliases_per_canonical)
        ]
        answers.append((canonical, aliases, None))
    return {"text": text, "answers": answers}


def test_real_bank_has_a_well_formed_score_for_every_active_question(record_property):
    scores = score_questions()

    assert len(scores) == len(QUESTIONS)
    assert {item["text"] for item in scores} == {question["text"] for question in QUESTIONS}
    assert all(
        set(item) == {"text", "class", "score", "breakdown", "grade", "issues"} for item in scores
    )
    assert all(item["class"] in {"BROAD", "FOCUSED", "CLOSED"} for item in scores)
    assert all(item["grade"] in {"A", "B", "C", "D"} for item in scores)
    assert all(isinstance(item["issues"], list) for item in scores)

    current_below_90 = questions_below_threshold(scores, 90)
    record_property("current_questions_below_90", len(current_below_90))
    assert 0 <= len(current_below_90) <= len(QUESTIONS)


def test_all_scores_are_within_zero_and_one_hundred():
    assert all(0 <= float(item["score"]) <= 100 for item in score_questions())


def test_synthetic_thin_question_scores_low_and_rich_question_scores_high():
    thin = _synthetic_question(
        "כתבו דברים שאפשר למצוא במקום דמיוני",
        canonical_count=5,
        aliases_per_canonical=0,
    )
    rich = _synthetic_question(
        "כתבו שמות של דמויות מסדרה דמיונית",
        canonical_count=90,
        aliases_per_canonical=2,
    )

    thin_score, rich_score = score_questions([thin, rich])

    assert thin_score["score"] < 40
    assert thin_score["grade"] == "D"
    assert thin_score["breakdown"]["heavy_depth_penalty"] is True
    assert rich_score["score"] >= 90
    assert rich_score["grade"] == "A"
    assert rich_score["issues"] == []


def test_complete_closed_set_can_score_one_hundred():
    question_text = "כתבו שמות של מדינות באירופה"
    complete = _synthetic_question(
        question_text,
        canonical_count=CLOSED_QUESTION_EXPECTED_SIZES[question_text],
        aliases_per_canonical=2,
    )

    result = score_questions([complete])[0]

    assert result["class"] == "CLOSED"
    assert result["score"] == 100
    assert result["grade"] == "A"
    assert result["breakdown"]["component_scores"] == {
        "completeness": 60.0,
        "alias_richness": 30.0,
        "hygiene": 10.0,
    }
    assert result["issues"] == []


def test_incomplete_closed_set_loses_completeness_points_proportionally():
    question_text = "כתבו שמות של מדינות באירופה"
    incomplete = _synthetic_question(
        question_text,
        canonical_count=23,
        aliases_per_canonical=2,
    )

    result = score_questions([incomplete])[0]

    assert result["class"] == "CLOSED"
    assert result["score"] == 70
    assert result["grade"] == "C"
    assert result["breakdown"]["component_scores"]["completeness"] == 30
    assert "breadth_of_forms" not in result["breakdown"]["component_scores"]
    assert result["breakdown"]["canonical_target"] == 46


@pytest.mark.parametrize("registry_key", CLOSED_QUESTION_EXPECTED_SIZES)
def test_every_closed_registry_key_is_an_active_question_text(registry_key):
    question_texts = {question["text"] for question in QUESTIONS}

    assert registry_key in question_texts


def test_minimum_gate_returns_exact_failing_set_worst_first():
    scores = [
        {"text": "passes exactly", "score": 90.0},
        {"text": "weakest", "score": 42.0},
        {"text": "passes comfortably", "score": 98.0},
        {"text": "nearly there", "score": 89.9},
    ]

    failing = questions_below_threshold(scores, 90)

    assert [item["text"] for item in failing] == ["weakest", "nearly there"]
