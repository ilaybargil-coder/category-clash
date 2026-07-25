from app.seed import QUESTIONS
from scripts.score_questions import questions_below_threshold, score_questions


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
    assert all(set(item) == {"text", "score", "breakdown", "grade", "issues"} for item in scores)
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


def test_minimum_gate_returns_exact_failing_set_worst_first():
    scores = [
        {"text": "passes exactly", "score": 90.0},
        {"text": "weakest", "score": 42.0},
        {"text": "passes comfortably", "score": 98.0},
        {"text": "nearly there", "score": 89.9},
    ]

    failing = questions_below_threshold(scores, 90)

    assert [item["text"] for item in failing] == ["weakest", "nearly there"]
