"""Saath visual style — clean white with warm amber accent.

Single CSS block + a hero HTML block. Injected via st.markdown(unsafe_allow_html=True).
"""

CSS = """
<style>
#MainMenu { visibility: hidden; }
footer { visibility: hidden; height: 0; }
header[data-testid="stHeader"] { background: transparent; z-index: 999; }

.stApp {
    background: #ffffff;
    color: #1f1d18;
}
.block-container {
    padding-top: 1rem !important;
}

/* Hero — minimal */
.saath-stage {
    margin: -1rem -1rem 8px -1rem;
    padding: 18px 24px 12px;
    text-align: center;
    border-bottom: 1px solid #ece7da;
    background: #ffffff;
}
.saath-icon { display: none; }
.saath-title {
    font-size: 1.7rem;
    font-weight: 700;
    color: #b8762e;
    letter-spacing: -0.5px;
    margin: 0;
}
.saath-subtitle {
    color: #8a8270;
    font-size: 0.78rem;
    margin-top: 2px;
    letter-spacing: 0.04em;
}
.saath-disclaimer {
    color: #8a8270;
    font-size: 0.74rem;
    line-height: 1.45;
    margin: 10px auto 4px;
    max-width: 640px;
    text-align: center;
    background: transparent;
    border: none;
    padding: 0;
}
.saath-disclaimer strong {
    color: #4a4338;
    font-weight: 600;
}

/* Crisis banner — muted red on cream */
.saath-crisis-banner {
    background: #fff5f5;
    border: 1px solid #f0c8c8;
    border-radius: 10px;
    padding: 10px 14px;
    margin: 10px 0;
    color: #8a3030;
    font-size: 0.85rem;
    line-height: 1.5;
}
.saath-crisis-banner strong { color: #6a1f1f; }
.saath-crisis-banner a {
    color: #b8762e; font-weight: 600; text-decoration: none;
}
.saath-crisis-banner a:hover {
    text-decoration: underline; color: #a36422;
}

/* PHQ-9 / GAD-7 question card */
.phq-progress {
    background: #f3efe7; border-radius: 999px; height: 4px;
    overflow: hidden; margin: 8px 0 18px 0;
}
.phq-progress > div {
    background: #b8762e;
    height: 100%; transition: width 240ms ease;
}
.phq-q-num {
    color: #8a8270; font-size: 0.74rem;
    letter-spacing: 0.1em; text-transform: uppercase;
}
.phq-q-text {
    color: #1f1d18; font-size: 1.1rem; font-weight: 500;
    line-height: 1.55; margin: 6px 0 18px 0;
}

/* Result card */
.saath-result {
    background: #faf7f0;
    border: 1px solid #ece7da;
    border-radius: 14px; padding: 20px;
    margin: 10px 0;
}
.saath-result.crisis {
    background: #fff5f5;
    border-color: #f0c8c8;
}
.saath-result-score {
    font-size: 2.6rem; font-weight: 700; color: #b8762e; line-height: 1;
}
.saath-result.crisis .saath-result-score { color: #a04545; }
.saath-result-label {
    color: #6e6960; font-size: 0.92rem; margin-top: 4px; letter-spacing: 0.04em;
}
.saath-result.crisis .saath-result-label { color: #8a3030; }
.saath-result-body {
    color: #2f2c25; line-height: 1.55; margin-top: 12px; font-size: 0.92rem;
}

/* Chat bubbles — borderless, subtle tints */
[data-testid="stChatMessage"] {
    border-radius: 14px; padding: 6px 10px; margin: 6px 0;
    background: transparent;
    border: none;
}
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) {
    background: #faf7f0;
}
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
    background: #f5f1e8;
}
[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] div {
    color: #1f1d18;
}

/* Buttons — flat, warm */
.stButton > button, .stDownloadButton > button {
    border-radius: 8px;
    border: 1px solid #d8d2c2;
    background: #ffffff;
    color: #1f1d18;
    font-weight: 500;
    transition: all 160ms ease;
}
.stButton > button:hover, .stDownloadButton > button:hover {
    border-color: #b8762e;
    background: #faf5e8;
    color: #b8762e;
}
.stButton > button[kind="primary"] {
    background: #b8762e;
    border: 1px solid #b8762e;
    color: #ffffff;
    font-weight: 600;
}
.stButton > button[kind="primary"]:hover {
    background: #a36422;
    border-color: #a36422;
    color: #ffffff;
}

/* Selectbox */
[data-baseweb="select"] > div {
    background: #ffffff !important;
    border-color: #d8d2c2 !important;
    color: #1f1d18 !important;
}
[data-baseweb="popover"] {
    background: #ffffff !important;
}
label {
    color: #6e6960 !important;
}

/* Chat input */
[data-testid="stChatInput"] {
    border-radius: 12px;
    border: 1px solid #d8d2c2;
    background: #ffffff;
}
[data-testid="stChatInput"]:focus-within {
    border-color: #b8762e;
    box-shadow: 0 0 0 1px #b8762e;
}
[data-testid="stChatInput"] textarea {
    color: #1f1d18 !important;
    background: transparent !important;
}

/* Markdown text — scoped narrowly so it doesn't override our hero/result/banner colors */
.stMarkdown p, .stMarkdown li {
    color: #2f2c25;
}
.stMarkdown p strong, .stMarkdown li strong { color: #1f1d18; }
.stMarkdown a { color: #b8762e; text-decoration: none; }
.stMarkdown a:hover { color: #a36422; text-decoration: underline; }

/* Alerts (warning/error) — light cream */
[data-testid="stAlert"] {
    background: #fff5f5;
    border: 1px solid #f0c8c8;
    color: #8a3030;
    border-radius: 10px;
}
[data-testid="stAlert"] p { color: #8a3030; }
[data-testid="stAlert"] strong { color: #6a1f1f; }

/* Mobile — tablets and below */
@media (max-width: 768px) {
    .block-container { padding: 0.6rem 0.7rem 6rem 0.7rem !important; }

    .saath-stage {
        margin: -1rem -0.7rem 6px -0.7rem;
        padding: 14px 16px 10px;
    }
    .saath-title { font-size: 1.5rem; }
    .saath-subtitle { font-size: 0.74rem; }
    .saath-disclaimer { font-size: 0.72rem; padding: 0 4px; }

    .stButton > button, .stDownloadButton > button {
        font-size: 0.85rem;
        white-space: normal;
        line-height: 1.2;
        min-height: 44px;          /* iOS tap-target minimum */
        padding: 8px 10px;
        word-break: break-word;
    }

    .phq-q-text { font-size: 1rem; line-height: 1.5; }
    .phq-q-num { font-size: 0.7rem; }
    .phq-progress { margin-bottom: 14px; }

    .saath-result { padding: 16px; border-radius: 12px; }
    .saath-result-score { font-size: 2.1rem; }
    .saath-result-label { font-size: 0.85rem; }
    .saath-result-body { font-size: 0.88rem; }

    .saath-crisis-banner {
        font-size: 0.8rem;
        padding: 9px 12px;
        line-height: 1.45;
    }

    [data-testid="stChatMessage"] { padding: 4px 8px; }
    [data-testid="stChatInput"] { border-radius: 10px; }
}

/* Mobile — phones */
@media (max-width: 480px) {
    .saath-title { font-size: 1.3rem; }
    .saath-subtitle { font-size: 0.7rem; }
    .saath-disclaimer { font-size: 0.7rem; line-height: 1.4; }

    .stButton > button, .stDownloadButton > button {
        font-size: 0.8rem;
        padding: 8px 6px;
    }

    .phq-q-text { font-size: 0.95rem; }
    .saath-result-score { font-size: 1.9rem; }

    /* 4-option PHQ-9 / GAD-7 answer row wraps to 2x2 on phones */
    [data-testid="stHorizontalBlock"]:has(> [data-testid="column"]:nth-child(4)) {
        flex-wrap: wrap;
        gap: 0.5rem 0;
    }
    [data-testid="stHorizontalBlock"]:has(> [data-testid="column"]:nth-child(4)) > [data-testid="column"] {
        flex: 1 1 calc(50% - 0.25rem) !important;
        min-width: calc(50% - 0.25rem) !important;
    }

    [data-testid="stBottom"] { padding-bottom: env(safe-area-inset-bottom); }
}
</style>
"""

HERO_HTML = """
<div class="saath-stage">
    <div class="saath-title">Saath</div>
    <div class="saath-subtitle">a quiet place to talk</div>
</div>
<div class="saath-disclaimer">
    Not a therapist — a listening companion. In crisis: <strong>iCALL 9152987821</strong> · <strong>Tele-MANAS 14416</strong>. Free, 24/7.
</div>
"""
