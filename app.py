"""Saath — empathetic listener with PHQ-9 / GAD-7 screening + crisis routing.

Flow:
    intro       — pick: depression check, anxiety check, both, or just talk
    screening   — runs the chosen instrument(s) one question at a time
    results     — score + severity + helplines (if relevant)
    chat        — empathetic streamed conversation, crisis banner always visible

Saath is NOT a therapist. It surfaces real Indian helplines whenever distress
is detected (keyword filter + LLM-level crisis instructions).
"""

import os

import streamlit as st
from dotenv import load_dotenv

from prompts import (
    LANGUAGES, MODEL, build_listener_prompt, GREETINGS_BY_LANG,
)
from styles import CSS, HERO_HTML
from engine import init_client, stream_groq
from screening import (
    PHQ9_QUESTIONS, PHQ9_INTRO, score_phq9,
    GAD7_QUESTIONS, GAD7_INTRO, score_gad7,
    OPTIONS, worst_bucket,
)
from crisis import HELPLINES, helplines_markdown, detect_crisis


# ---------------------------------------------------------------------------
# Bootstrap
# ---------------------------------------------------------------------------

load_dotenv()


def _load_api_key() -> str | None:
    try:
        key = st.secrets.get("GROQ_API_KEY")
        if key:
            return key
    except Exception:
        pass
    return os.getenv("GROQ_API_KEY")


st.set_page_config(
    page_title="Saath — a quiet place to talk",
    page_icon="💙",
    layout="centered",
    initial_sidebar_state="collapsed",
)
st.markdown(CSS, unsafe_allow_html=True)
st.markdown(HERO_HTML, unsafe_allow_html=True)

API_KEY = _load_api_key()
if not API_KEY:
    st.error("Missing GROQ_API_KEY. Set it in Streamlit Cloud secrets or your local .env.")
    st.stop()

init_client(API_KEY)


# ---------------------------------------------------------------------------
# Session state
# ---------------------------------------------------------------------------

ss = st.session_state
ss.setdefault("phase", "intro")           # intro | screening | results | chat
ss.setdefault("language", "Hinglish")
ss.setdefault("screening_kind", None)     # None | "phq9" | "gad7" | "both"
ss.setdefault("phq9_idx", 0)
ss.setdefault("phq9_answers", [])
ss.setdefault("phq9_result", None)
ss.setdefault("gad7_idx", 0)
ss.setdefault("gad7_answers", [])
ss.setdefault("gad7_result", None)
ss.setdefault("severity", None)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def render_crisis_banner() -> None:
    """Always-visible helpline strip above chat."""
    helpline_html = " · ".join(
        f"<a href='{h['tel']}'><strong>{h['name']}</strong> — {h['number']}</a>"
        for h in HELPLINES[:3]
    )
    st.markdown(
        f"""
        <div class="saath-crisis-banner">
            🆘 <strong>If you're in crisis right now:</strong><br>{helpline_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def reset_to_intro() -> None:
    ss.phase = "intro"
    ss.screening_kind = None
    ss.phq9_idx = 0
    ss.phq9_answers = []
    ss.phq9_result = None
    ss.gad7_idx = 0
    ss.gad7_answers = []
    ss.gad7_result = None
    ss.severity = None
    ss.pop("messages", None)


def _start_screening(kind: str) -> None:
    ss.screening_kind = kind
    ss.phq9_idx = 0
    ss.phq9_answers = []
    ss.phq9_result = None
    ss.gad7_idx = 0
    ss.gad7_answers = []
    ss.gad7_result = None
    ss.phase = "screening"
    st.rerun()


def seed_chat() -> None:
    """Initialise the chat with system prompt + a warm opening greeting."""
    ss.messages = [
        {"role": "system", "content": build_listener_prompt(ss.severity, ss.language)},
        {"role": "assistant", "content": GREETINGS_BY_LANG.get(ss.language, GREETINGS_BY_LANG["English"])},
    ]


def result_message(res: dict) -> str:
    bucket = res["bucket"]
    if bucket == "crisis":
        return ("You marked having thoughts of being better off dead, or hurting yourself. "
                "I'm really glad you told me. Please reach out to a helpline right now — "
                "you don't have to do this alone. Numbers are below. I'll be here when you're back.")
    if bucket == "severe":
        return ("Things sound really heavy. A mental-health professional or a helpline can help. "
                "We can talk too — I'll listen.")
    if bucket == "moderately_severe":
        return ("You're carrying a lot. A counsellor can help — and helplines are free if cost or "
                "access is the blocker. I'm here whenever you want to talk.")
    if bucket == "moderate":
        return ("Moderate-range distress. A counsellor can help. So can a friend who listens — "
                "I'm here for the latter.")
    if bucket == "mild":
        return "Some mild symptoms. Often it helps just to talk it out. Want to?"
    return ("Score-wise, relatively okay. That doesn't mean nothing's going on — "
            "want to talk anyway?")


# ---------------------------------------------------------------------------
# Phase: intro
# ---------------------------------------------------------------------------

def render_intro() -> None:
    st.markdown(
        "<div style='text-align:center; max-width: 640px; margin: 18px auto 14px; "
        "color: #c8c3b8; font-size: 1rem; line-height: 1.6;'>"
        "Hey. Glad you came by.<br><br>"
        "Want a quick check-in first, or just talk?"
        "</div>",
        unsafe_allow_html=True,
    )

    lang_col, _ = st.columns([1, 2])
    with lang_col:
        ss.language = st.selectbox(
            "Language", LANGUAGES,
            index=LANGUAGES.index(ss.language),
            key="_lang_intro",
        )

    c1, c2 = st.columns(2)
    with c1:
        if st.button("Depression check  ·  PHQ-9 · 9q",
                     use_container_width=True, key="_btn_phq9"):
            _start_screening("phq9")
    with c2:
        if st.button("Anxiety check  ·  GAD-7 · 7q",
                     use_container_width=True, key="_btn_gad7"):
            _start_screening("gad7")

    c3, c4 = st.columns(2)
    with c3:
        if st.button("Both checks  ·  16q · ~2 min",
                     use_container_width=True, key="_btn_both"):
            _start_screening("both")
    with c4:
        if st.button("Just talk →", type="primary",
                     use_container_width=True, key="_btn_talk"):
            ss.phase = "chat"
            ss.severity = None
            seed_chat()
            st.rerun()


# ---------------------------------------------------------------------------
# Phase: screening (PHQ-9 / GAD-7 / both)
# ---------------------------------------------------------------------------

def _active_instrument() -> str:
    """Decide which screener is currently being shown."""
    kind = ss.screening_kind
    if kind == "phq9":
        return "phq9"
    if kind == "gad7":
        return "gad7"
    if kind == "both":
        return "phq9" if ss.phq9_result is None else "gad7"
    return "phq9"


def render_screening() -> None:
    if ss.screening_kind is None:
        ss.phase = "intro"
        st.rerun()
        return

    current = _active_instrument()

    if current == "phq9":
        idx = ss.phq9_idx
        questions = PHQ9_QUESTIONS
        intro_text = PHQ9_INTRO
        instrument_label = "PHQ-9 · DEPRESSION"
    else:
        idx = ss.gad7_idx
        questions = GAD7_QUESTIONS
        intro_text = GAD7_INTRO
        instrument_label = "GAD-7 · ANXIETY"

    total = len(questions)
    pct = int((idx / total) * 100)

    suffix = ""
    if ss.screening_kind == "both":
        step = "1 of 2" if current == "phq9" else "2 of 2"
        suffix = f" · part {step}"

    st.markdown(
        f"""
        <div class="phq-progress"><div style="width:{pct}%;"></div></div>
        <div class="phq-q-num">{instrument_label}{suffix} · QUESTION {idx + 1} OF {total}</div>
        <div class="phq-q-text">{intro_text}<br>{questions[idx]}</div>
        """,
        unsafe_allow_html=True,
    )

    cols = st.columns(len(OPTIONS))
    for i, (label, val) in enumerate(OPTIONS):
        with cols[i]:
            if st.button(label, key=f"{current}_{idx}_{val}", use_container_width=True):
                _record_answer(current, val)
                st.rerun()

    st.divider()
    skip_col, _ = st.columns([1, 3])
    with skip_col:
        if st.button("Skip", key="_skip_screen", use_container_width=True):
            ss.phase = "chat"
            ss.severity = None
            seed_chat()
            st.rerun()


def _record_answer(current: str, val: int) -> None:
    """Append answer; advance to next question, next instrument, or results."""
    kind = ss.screening_kind

    if current == "phq9":
        ss.phq9_answers.append(val)
        if ss.phq9_idx + 1 < len(PHQ9_QUESTIONS):
            ss.phq9_idx += 1
            return
        ss.phq9_result = score_phq9(ss.phq9_answers)
        if kind == "both":
            return  # next render loop will pick up GAD-7
        ss.severity = ss.phq9_result["bucket"]
        ss.phase = "results"
        return

    # current == "gad7"
    ss.gad7_answers.append(val)
    if ss.gad7_idx + 1 < len(GAD7_QUESTIONS):
        ss.gad7_idx += 1
        return
    ss.gad7_result = score_gad7(ss.gad7_answers)
    if kind == "both":
        ss.severity = worst_bucket(ss.phq9_result["bucket"], ss.gad7_result["bucket"])
    else:
        ss.severity = ss.gad7_result["bucket"]
    ss.phase = "results"


# ---------------------------------------------------------------------------
# Phase: results
# ---------------------------------------------------------------------------

def render_results() -> None:
    is_crisis = ss.severity == "crisis"

    cards: list[tuple[str, dict]] = []
    if ss.phq9_result:
        cards.append(("PHQ-9 · Depression", ss.phq9_result))
    if ss.gad7_result:
        cards.append(("GAD-7 · Anxiety", ss.gad7_result))

    for label, res in cards:
        crisis_class = "crisis" if res.get("q9", 0) > 0 else ""
        st.markdown(
            f"""
            <div class="saath-result {crisis_class}">
                <div class="phq-q-num">{label}</div>
                <div class="saath-result-score">{res['total']}<span style="font-size:0.95rem; opacity:0.55;"> / {res['max']}</span></div>
                <div class="saath-result-label">{res['label']}</div>
                <div class="saath-result-body">{result_message(res)}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    if is_crisis or ss.severity in ("severe", "moderately_severe"):
        st.markdown(helplines_markdown())

    st.markdown(
        "<div style='color:#6f6a5e; font-size:0.78rem; margin-top:10px;'>"
        "Screening snapshots, not diagnoses. PHQ-9 and GAD-7 are validated tools — "
        "but a number isn't a verdict."
        "</div>",
        unsafe_allow_html=True,
    )

    if st.button("Continue — I want to talk →", type="primary", use_container_width=True):
        ss.phase = "chat"
        seed_chat()
        st.rerun()


# ---------------------------------------------------------------------------
# Phase: chat
# ---------------------------------------------------------------------------

def render_chat() -> None:
    render_crisis_banner()

    top_cols = st.columns([3, 1, 1])
    with top_cols[1]:
        if st.button("🔁 Re-take", use_container_width=True,
                     help="Re-take the check-in"):
            reset_to_intro()
            st.rerun()
    with top_cols[2]:
        if st.button("🔄 Reset chat", use_container_width=True):
            seed_chat()
            st.rerun()

    for msg in ss.messages:
        if msg["role"] == "system":
            continue
        avatar = "💙" if msg["role"] == "assistant" else "🙂"
        with st.chat_message(msg["role"], avatar=avatar):
            st.write(msg["content"])

    # Stream a reply when waiting on bot
    if ss.messages[-1]["role"] == "user":
        if detect_crisis(ss.messages[-1]["content"]):
            st.warning(
                "If you're in danger right now, please call **iCALL — 9152987821** "
                "(free, 24/7). I'm still here too."
            )

        with st.chat_message("assistant", avatar="💙"):
            try:
                full = st.write_stream(stream_groq(ss.messages, MODEL, temperature=0.7))
            except Exception as e:
                st.error(f"Error: {e}")
                ss.messages.pop()
                return
        ss.messages.append({"role": "assistant", "content": full})
        st.rerun()

    if user_input := st.chat_input("Take your time. Tell me what's on your mind..."):
        ss.messages.append({"role": "user", "content": user_input})
        st.rerun()


# ---------------------------------------------------------------------------
# Router
# ---------------------------------------------------------------------------

phase = ss.phase
if phase == "intro":
    render_intro()
elif phase == "screening":
    render_screening()
elif phase == "results":
    render_results()
elif phase == "chat":
    render_chat()
else:
    ss.phase = "intro"
    st.rerun()
