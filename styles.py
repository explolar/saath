"""Saath visual style — dark, warm, "midnight conversation" palette.

Single CSS block + a hero HTML block. Injected via st.markdown(unsafe_allow_html=True).
"""

CSS = """
<style>
#MainMenu { visibility: hidden; }
footer { visibility: hidden; height: 0; }
header[data-testid="stHeader"] { background: transparent; z-index: 999; }

.stApp {
    background: #0e0f14;
    color: #e8e3d8;
}
.block-container {
    padding-top: 1rem !important;
}

/* Hero — minimal */
.saath-stage {
    margin: -1rem -1rem 8px -1rem;
    padding: 18px 24px 12px;
    text-align: center;
    border-bottom: 1px solid #2a2b33;
}
.saath-icon { display: none; }
.saath-title {
    font-size: 1.7rem;
    font-weight: 700;
    color: #e8a85a;
    letter-spacing: -0.5px;
    margin: 0;
}
.saath-subtitle {
    color: #6f6a5e;
    font-size: 0.78rem;
    margin-top: 2px;
    letter-spacing: 0.04em;
}
.saath-disclaimer {
    color: #6f6a5e;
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
    color: #c8c3b8;
    font-weight: 600;
}

/* Crisis banner — calm red, not shouty */
.saath-crisis-banner {
    background: #251818;
    border: 1px solid #4a2a2a;
    border-radius: 10px;
    padding: 10px 14px;
    margin: 10px 0;
    color: #d4a8a8;
    font-size: 0.85rem;
    line-height: 1.5;
}
.saath-crisis-banner strong { color: #e8a8a8; }
.saath-crisis-banner a {
    color: #e8a85a; font-weight: 600; text-decoration: none;
}
.saath-crisis-banner a:hover {
    text-decoration: underline; color: #f0bb74;
}

/* PHQ-9 / GAD-7 question card */
.phq-progress {
    background: #1a1b22; border-radius: 999px; height: 4px;
    overflow: hidden; margin: 8px 0 18px 0;
}
.phq-progress > div {
    background: #e8a85a;
    height: 100%; transition: width 240ms ease;
}
.phq-q-num {
    color: #6f6a5e; font-size: 0.74rem;
    letter-spacing: 0.1em; text-transform: uppercase;
}
.phq-q-text {
    color: #e8e3d8; font-size: 1.1rem; font-weight: 500;
    line-height: 1.55; margin: 6px 0 18px 0;
}

/* Result card */
.saath-result {
    background: #181922;
    border: 1px solid #2a2b33;
    border-radius: 14px; padding: 20px;
    margin: 10px 0;
}
.saath-result.crisis {
    background: #251818;
    border-color: #4a2a2a;
}
.saath-result-score {
    font-size: 2.6rem; font-weight: 700; color: #e8a85a; line-height: 1;
}
.saath-result.crisis .saath-result-score { color: #e89090; }
.saath-result-label {
    color: #9a9385; font-size: 0.92rem; margin-top: 4px; letter-spacing: 0.04em;
}
.saath-result.crisis .saath-result-label { color: #d4a8a8; }
.saath-result-body {
    color: #c8c3b8; line-height: 1.55; margin-top: 12px; font-size: 0.92rem;
}

/* Chat bubbles — borderless, subtle tints */
[data-testid="stChatMessage"] {
    border-radius: 14px; padding: 6px 10px; margin: 6px 0;
    background: transparent;
    border: none;
}
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) {
    background: #181922;
}
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
    background: #1f1d18;
}
[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] div {
    color: #e8e3d8;
}

/* Buttons — flat, warm */
.stButton > button, .stDownloadButton > button {
    border-radius: 8px;
    border: 1px solid #3a3b44;
    background: #181922;
    color: #e8e3d8;
    font-weight: 500;
    transition: all 160ms ease;
}
.stButton > button:hover, .stDownloadButton > button:hover {
    border-color: #e8a85a;
    background: #1f2030;
    color: #e8a85a;
}
.stButton > button[kind="primary"] {
    background: #e8a85a;
    border: 1px solid #e8a85a;
    color: #0e0f14;
    font-weight: 600;
}
.stButton > button[kind="primary"]:hover {
    background: #f0bb74;
    border-color: #f0bb74;
    color: #0e0f14;
}

/* Selectbox */
[data-baseweb="select"] > div {
    background: #181922 !important;
    border-color: #3a3b44 !important;
    color: #e8e3d8 !important;
}
[data-baseweb="popover"] {
    background: #181922 !important;
}
label {
    color: #9a9385 !important;
}

/* Chat input */
[data-testid="stChatInput"] {
    border-radius: 12px;
    border: 1px solid #3a3b44;
    background: #181922;
}
[data-testid="stChatInput"]:focus-within {
    border-color: #e8a85a;
    box-shadow: 0 0 0 1px #e8a85a;
}
[data-testid="stChatInput"] textarea {
    color: #e8e3d8 !important;
    background: transparent !important;
}

/* Markdown text */
.stMarkdown, .stMarkdown p, .stMarkdown li, .stMarkdown div {
    color: #c8c3b8;
}
.stMarkdown strong { color: #e8e3d8; }
.stMarkdown a { color: #e8a85a; text-decoration: none; }
.stMarkdown a:hover { color: #f0bb74; text-decoration: underline; }

/* Alerts (warning/error) — match dark */
[data-testid="stAlert"] {
    background: #251818;
    border: 1px solid #4a2a2a;
    color: #d4a8a8;
    border-radius: 10px;
}
[data-testid="stAlert"] p { color: #d4a8a8; }
[data-testid="stAlert"] strong { color: #e8a8a8; }

/* Mobile */
@media (max-width: 768px) {
    .saath-stage { padding: 14px 16px 10px; }
    .saath-title { font-size: 1.4rem; }
    .stButton > button { font-size: 0.85rem; white-space: normal; line-height: 1.2; }
    .block-container { padding: 1rem 0.6rem 6rem 0.6rem !important; }
}
@media (max-width: 480px) {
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
