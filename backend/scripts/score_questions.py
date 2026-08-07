"""Score every active question in the curated question bank.

Run from ``backend`` with::

    python -m scripts.score_questions
    python -m scripts.score_questions --json
    python -m scripts.score_questions --min 90
"""

from __future__ import annotations

import argparse
import json
import statistics
from collections import Counter
from collections.abc import Mapping, Sequence
from typing import Any

from app.game.validator import normalize_answer
from app.seed import QUESTIONS

DEPTH_WEIGHT = 45.0
CLOSED_COMPLETENESS_WEIGHT = 60.0
ALIAS_RICHNESS_WEIGHT = 30.0
FORMS_BREADTH_WEIGHT = 15.0
HYGIENE_WEIGHT = 10.0

BROAD_CANONICAL_TARGET = 130
FOCUSED_CANONICAL_TARGET = 90
BROAD_FORMS_TARGET = 280
FOCUSED_FORMS_TARGET = 200
ALIAS_RICHNESS_TARGET = 2.2

# Authoritative or deliberately curated complete sets. Add one exact bank text
# and its expected canonical count per line when another closed set is approved.
CLOSED_QUESTION_EXPECTED_SIZES: dict[str, int] = {
    "כתבו שמות של ערי בירה בעולם": 205,
    "כתבו שמות של ערים בישראל": 82,
    # 100 covers the practical livestock, farmed wildlife, aquaculture, and working-animal set.
    "כתבו שמות של חיות משק וחווה": 100,
    "כתבו שמות של מדינות באסיה": 50,
    "כתבו שמות של גרמי שמיים במערכת השמש": 130,
    "כתבו שמות של סטנדאפיסטים ישראליים": 30,
    "כתבו שמות של מדינות בארצות הברית": 50,
    "כתבו שמות של מדינות באפריקה": 54,
    "כתבו שמות של מדינות באירופה": 46,
    # 80 covers the plausible Hebrew vocabulary of tropical and subtropical fruits.
    "כתבו שמות של פירות טרופיים": 80,
    # 80 covers green vegetables, leafy greens, herbs, sprouts, and specialty produce.
    "כתבו שמות של ירקות ירוקים": 80,
    # 68 = 51 LA28 disciplines, Paris 2024 breaking, and 16 Milano Cortina disciplines.
    "כתבו שמות של ענפי ספורט אולימפיים": 68,
    # The FCI's March 2026 authoritative registry recognizes 364 dog breeds.
    "כתבו שמות של גזעי כלבים": 364,
}

# Explicit open-ended constructions win over focused markers. This matters for
# phrases such as "things found at an airport", which name a place but are not
# a finite inventory of named entities.
_BROAD_MARKERS = (
    "דברים ",
    "מה אנשים",
    "שאוכלים",
    "ששמים",
    "שקונים",
    "שמקפיאים",
    "שלוקחים",
    "things ",
    "items ",
    "what people",
    "what you",
)
_FOCUSED_MARKERS = (
    "מדינות",
    "ערי בירה",
    "ערים בישראל",
    "מותג",
    "גזעי",
    "גרמי שמיים",
    "סטנדאפיסט",
    "זמרים",
    "זמרות",
    "סרטים",
    "משחקי מחשב",
    "גיבורי על",
    "דמויות",
    "סדרות טלוויזיה",
    "שחקני כדורגל",
    "קבוצות כדורגל",
    "רשתות מזון",
    "אפליקציות",
    "חברות טכנולוגיה",
    "תוכניות ריאליטי",
    "נהרות בעולם",
    "שפות מדוברות",
    "countries",
    "cities",
    "characters",
    "brands",
    "films",
    "movies",
    "named ",
)


def classify_question(question_text: str) -> str:
    """Classify a question as CLOSED, BROAD, or FOCUSED."""

    if question_text in CLOSED_QUESTION_EXPECTED_SIZES:
        return "CLOSED"
    lowered = question_text.casefold()
    if any(marker in lowered for marker in _BROAD_MARKERS):
        return "BROAD"
    if any(marker in lowered for marker in _FOCUSED_MARKERS):
        return "FOCUSED"
    return "BROAD"


def _question_hygiene(
    answers: Sequence[Sequence[Any]],
) -> tuple[int, list[str], list[str], list[tuple[str, str]]]:
    forms: dict[str, str] = {}
    collisions: list[str] = []
    canonical_counts: Counter[str] = Counter()
    canonical_texts: list[tuple[str, str]] = []

    for canonical, aliases, _semantic_group in answers:
        canonical_counts[canonical] += 1
        canonical_texts.append((canonical, canonical.strip().casefold()))
        for form in (canonical, *aliases):
            normalized = normalize_answer(form)
            if not normalized:
                collisions.append(f"empty form for {canonical!r}")
                continue
            previous = forms.get(normalized)
            if previous is not None and previous != canonical:
                collisions.append(f"{form!r} -> {canonical!r} conflicts with {previous!r}")
            else:
                forms[normalized] = canonical

    duplicate_canonicals = sorted(
        canonical for canonical, count in canonical_counts.items() if count > 1
    )
    substring_duplicates: set[tuple[str, str]] = set()
    for index, (left, comparable_left) in enumerate(canonical_texts):
        if not comparable_left:
            continue
        for right, comparable_right in canonical_texts[index + 1 :]:
            if not comparable_right or comparable_left == comparable_right:
                continue
            if comparable_left in comparable_right:
                substring_duplicates.add((left, right))
            elif comparable_right in comparable_left:
                substring_duplicates.add((right, left))

    return (
        len(forms),
        sorted(collisions),
        duplicate_canonicals,
        sorted(substring_duplicates),
    )


def _depth_score(canonical_count: int, target: int) -> tuple[float, bool]:
    ratio = canonical_count / target
    score = DEPTH_WEIGHT * min(ratio, 1.0)
    heavy_penalty_applied = ratio < 0.6
    if heavy_penalty_applied:
        score *= 0.5
    return score, heavy_penalty_applied


def _grade(score: float) -> str:
    if score >= 90:
        return "A"
    if score >= 75:
        return "B"
    if score >= 60:
        return "C"
    return "D"


def _score_question(question: Mapping[str, Any]) -> dict[str, object]:
    text = str(question["text"])
    answers = question["answers"]
    classification = classify_question(text)
    if classification == "CLOSED":
        canonical_target = CLOSED_QUESTION_EXPECTED_SIZES[text]
        forms_target = None
    else:
        canonical_target = (
            BROAD_CANONICAL_TARGET if classification == "BROAD" else FOCUSED_CANONICAL_TARGET
        )
        forms_target = BROAD_FORMS_TARGET if classification == "BROAD" else FOCUSED_FORMS_TARGET

    canonical_count = len(answers)
    (
        accepted_exact_forms,
        normalized_collisions,
        duplicate_canonicals,
        substring_duplicates,
    ) = _question_hygiene(answers)
    average_forms = accepted_exact_forms / canonical_count if canonical_count else 0.0

    alias_score = ALIAS_RICHNESS_WEIGHT * min(
        average_forms / ALIAS_RICHNESS_TARGET,
        1.0,
    )
    hygiene_deduction = (
        2 * len(normalized_collisions) + 2 * len(duplicate_canonicals) + len(substring_duplicates)
    )
    hygiene_score = max(HYGIENE_WEIGHT - hygiene_deduction, 0.0)

    if classification == "CLOSED":
        completeness_score = CLOSED_COMPLETENESS_WEIGHT * min(
            canonical_count / canonical_target,
            1.0,
        )
        heavy_penalty_applied = False
        component_scores = {
            "completeness": round(completeness_score, 2),
            "alias_richness": round(alias_score, 2),
            "hygiene": round(hygiene_score, 2),
        }
    else:
        depth_score, heavy_penalty_applied = _depth_score(canonical_count, canonical_target)
        forms_score = FORMS_BREADTH_WEIGHT * min(accepted_exact_forms / forms_target, 1.0)
        component_scores = {
            "depth": round(depth_score, 2),
            "alias_richness": round(alias_score, 2),
            "breadth_of_forms": round(forms_score, 2),
            "hygiene": round(hygiene_score, 2),
        }
    score = round(sum(component_scores.values()), 1)

    issues: list[str] = []
    if canonical_count < canonical_target:
        issues.append(f"רק {canonical_count} תשובות — יעד {canonical_target}")
    if average_forms < ALIAS_RICHNESS_TARGET:
        issues.append(f"ממוצע {average_forms:.1f} צורות לתשובה — יעד {ALIAS_RICHNESS_TARGET:.1f}")
    if forms_target is not None and accepted_exact_forms < forms_target:
        issues.append(f"רק {accepted_exact_forms} צורות מדויקות — יעד {forms_target}")
    if normalized_collisions:
        issues.append(f"{len(normalized_collisions)} התנגשויות לאחר נרמול")
    if duplicate_canonicals:
        examples = ", ".join(duplicate_canonicals[:3])
        issues.append(f"{len(duplicate_canonicals)} תשובות קנוניות כפולות: {examples}")
    if substring_duplicates:
        examples = ", ".join(f"{short!r} בתוך {long!r}" for short, long in substring_duplicates[:3])
        issues.append(f"{len(substring_duplicates)} זוגות תשובות עם כפילות כתת-מחרוזת: {examples}")

    return {
        "text": text,
        "class": classification,
        "score": score,
        "breakdown": {
            "classification": classification,
            "canonical_answers": canonical_count,
            "canonical_target": canonical_target,
            "accepted_exact_forms": accepted_exact_forms,
            "forms_target": forms_target,
            "average_forms_per_canonical": round(average_forms, 2),
            "average_forms_target": ALIAS_RICHNESS_TARGET,
            "normalized_collisions": len(normalized_collisions),
            "duplicate_canonicals": len(duplicate_canonicals),
            "substring_duplicates": len(substring_duplicates),
            "heavy_depth_penalty": heavy_penalty_applied,
            "component_scores": component_scores,
        },
        "grade": _grade(score),
        "issues": issues,
    }


def score_questions(
    questions: Sequence[Mapping[str, Any]] | None = None,
) -> list[dict[str, object]]:
    """Return a deterministic quality score for every supplied active question."""

    active_questions = QUESTIONS if questions is None else questions
    return [_score_question(question) for question in active_questions]


def questions_below_threshold(
    scores: Sequence[Mapping[str, object]],
    threshold: float,
) -> list[Mapping[str, object]]:
    """Return scores that fail a minimum threshold, worst first."""

    return sorted(
        (item for item in scores if float(item["score"]) < threshold),
        key=lambda item: (float(item["score"]), str(item["text"])),
    )


def _sorted_scores(scores: Sequence[dict[str, object]]) -> list[dict[str, object]]:
    return sorted(scores, key=lambda item: (float(item["score"]), str(item["text"])))


def _summary(scores: Sequence[Mapping[str, object]]) -> dict[str, object]:
    numeric_scores = [float(item["score"]) for item in scores]
    return {
        "questions": len(scores),
        "below_90": len(questions_below_threshold(scores, 90)),
        "median_score": round(statistics.median(numeric_scores), 1) if numeric_scores else 0.0,
    }


def _print_table(scores: Sequence[Mapping[str, object]]) -> None:
    print(f"{'SCORE':>5}  {'CANON':>5}  {'AVG FORMS':>9}  {'GRADE':>5}  {'CLASS':>7}  QUESTION")
    for item in scores:
        breakdown = item["breakdown"]
        print(
            f"{float(item['score']):5.1f}  "
            f"{int(breakdown['canonical_answers']):5d}  "
            f"{float(breakdown['average_forms_per_canonical']):9.2f}  "
            f"{str(item['grade']):>5}  "
            f"{str(item['class']):>7}  "
            f"{item['text']}"
        )

    summary = _summary(scores)
    print(
        f"Below 90: {summary['below_90']}/{summary['questions']} | "
        f"Median score: {summary['median_score']:.1f}"
    )


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    parser.add_argument(
        "--min",
        dest="minimum",
        type=float,
        help="exit non-zero if any question scores below this threshold",
    )
    args = parser.parse_args(argv)

    scores = _sorted_scores(score_questions())
    summary = _summary(scores)
    if args.minimum is not None:
        summary["minimum"] = args.minimum
        summary["below_minimum"] = len(questions_below_threshold(scores, args.minimum))

    if args.json:
        print(
            json.dumps(
                {"summary": summary, "questions": scores},
                ensure_ascii=False,
                indent=2,
                sort_keys=True,
            )
        )
    else:
        _print_table(scores)

    return 1 if args.minimum is not None and questions_below_threshold(scores, args.minimum) else 0


if __name__ == "__main__":
    raise SystemExit(main())
