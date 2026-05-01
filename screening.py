"""PHQ-9 depression + GAD-7 anxiety screening instruments.

Both are public-domain validated screeners. Per-item scoring 0-3
(Not at all -> Nearly every day) over the last 2 weeks.

PHQ-9 totals 0-27. PHQ-9 Q9 (suicidal ideation) is safety-critical:
any score > 0 forces "crisis" regardless of total.

GAD-7 totals 0-21. No safety-override item.

Severity buckets:
    PHQ-9: 0-4 minimal / 5-9 mild / 10-14 moderate / 15-19 mod-severe / 20-27 severe
    GAD-7: 0-4 minimal / 5-9 mild / 10-14 moderate / 15-21 severe
"""

PHQ9_INTRO = "Over the last 2 weeks, how often have you been bothered by:"
GAD7_INTRO = "Over the last 2 weeks, how often have you been bothered by:"

PHQ9_QUESTIONS: list[str] = [
    "Little interest or pleasure in doing things",
    "Feeling down, depressed, or hopeless",
    "Trouble falling or staying asleep, or sleeping too much",
    "Feeling tired or having little energy",
    "Poor appetite or overeating",
    "Feeling bad about yourself — that you are a failure or have let yourself or your family down",
    "Trouble concentrating on things, such as reading or watching something",
    "Moving or speaking so slowly others have noticed — or the opposite, being fidgety / restless",
    "Thoughts that you would be better off dead, or thoughts of hurting yourself in some way",
]

GAD7_QUESTIONS: list[str] = [
    "Feeling nervous, anxious, or on edge",
    "Not being able to stop or control worrying",
    "Worrying too much about different things",
    "Trouble relaxing",
    "Being so restless that it is hard to sit still",
    "Becoming easily annoyed or irritable",
    "Feeling afraid, as if something awful might happen",
]

OPTIONS: list[tuple[str, int]] = [
    ("Not at all", 0),
    ("Several days", 1),
    ("More than half the days", 2),
    ("Nearly every day", 3),
]

# Backwards-compatible aliases
PHQ9_OPTIONS = OPTIONS
GAD7_OPTIONS = OPTIONS

SEVERITY_LABELS = {
    "minimal":            "Minimal symptoms",
    "mild":               "Mild",
    "moderate":           "Moderate",
    "moderately_severe":  "Moderately severe",
    "severe":             "Severe",
    "crisis":             "Safety check needed",
}

# Worst -> best, for combining results across instruments
_SEVERITY_RANK = {
    "crisis": 6,
    "severe": 5,
    "moderately_severe": 4,
    "moderate": 3,
    "mild": 2,
    "minimal": 1,
}


def score_phq9(answers: list[int]) -> dict:
    """Compute total, Q9 flag, and severity bucket from 9 answers (each 0-3)."""
    if len(answers) != 9:
        raise ValueError("PHQ-9 requires exactly 9 answers")
    total = sum(answers)
    q9 = answers[8]

    if total <= 4:
        bucket = "minimal"
    elif total <= 9:
        bucket = "mild"
    elif total <= 14:
        bucket = "moderate"
    elif total <= 19:
        bucket = "moderately_severe"
    else:
        bucket = "severe"

    if q9 > 0:
        bucket = "crisis"

    return {
        "instrument": "PHQ-9",
        "total": total,
        "max": 27,
        "q9": q9,
        "bucket": bucket,
        "label": SEVERITY_LABELS[bucket],
    }


def score_gad7(answers: list[int]) -> dict:
    """Compute total and severity bucket from 7 answers (each 0-3)."""
    if len(answers) != 7:
        raise ValueError("GAD-7 requires exactly 7 answers")
    total = sum(answers)

    if total <= 4:
        bucket = "minimal"
    elif total <= 9:
        bucket = "mild"
    elif total <= 14:
        bucket = "moderate"
    else:
        bucket = "severe"

    return {
        "instrument": "GAD-7",
        "total": total,
        "max": 21,
        "bucket": bucket,
        "label": SEVERITY_LABELS[bucket],
    }


def worst_bucket(*buckets: str) -> str:
    """Return the most-severe bucket among the inputs."""
    return max(buckets, key=lambda b: _SEVERITY_RANK.get(b, 0))
