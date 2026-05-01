"""India crisis helplines + lightweight keyword-based crisis detection."""

HELPLINES: list[dict[str, str]] = [
    {"name": "iCALL (TISS)",      "number": "9152987821",     "tel": "tel:9152987821"},
    {"name": "Vandrevala",         "number": "1860-2662-345",  "tel": "tel:18602662345"},
    {"name": "AASRA",              "number": "9820466726",     "tel": "tel:9820466726"},
    {"name": "KIRAN (Govt)",       "number": "1800-599-0019",  "tel": "tel:18005990019"},
    {"name": "Tele-MANAS (Govt)",  "number": "14416",          "tel": "tel:14416"},
]

_CRISIS_KEYWORDS: tuple[str, ...] = (
    # English
    "kill myself", "killing myself", "end my life", "ending my life",
    "want to die", "wanna die", "want to be dead", "rather be dead",
    "better off dead", "no reason to live", "no point living",
    "suicide", "suicidal", "harm myself", "hurt myself", "self harm", "self-harm",
    "can't go on", "cant go on", "give up on life", "ending it all",
    "ending it tonight", "tonight is the night",
    # Hinglish / Hindi (roman)
    "marna chahta", "marna chahti", "marna hai", "khatam karna", "khatam kar dena",
    "zinda nahi rehna", "atmahatya", "khud ko maarna", "khud ko khatam",
    "jeene ka mann nahi", "jeene ka mn nhi",
    # Tanglish
    "saaganum", "saagathaan", "uyir vidanum", "uyir vaikaradhukku",
    # Spanish
    "quiero morir", "matarme", "suicidarme",
    # French
    "veux mourir", "me tuer", "suicider",
)


def detect_crisis(text: str) -> bool:
    """Fast lowercase substring scan for crisis signals."""
    if not text:
        return False
    lo = text.lower()
    return any(k in lo for k in _CRISIS_KEYWORDS)


def helplines_markdown() -> str:
    rows = ["**Right now you can call (free, 24/7, confidential):**"]
    for h in HELPLINES:
        rows.append(f"- **{h['name']}** — [{h['number']}]({h['tel']})")
    return "\n".join(rows)
