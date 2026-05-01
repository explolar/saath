# 💙 Saath

A quiet place to talk. PHQ-9 mental-health check-in + an empathetic listener that always surfaces real Indian helplines.

**Saath is NOT a therapist.** It's a listening companion. If you're in crisis right now, please call:
- **iCALL (TISS)** — [9152987821](tel:9152987821)
- **Vandrevala** — [1860-2662-345](tel:18602662345)
- **Tele-MANAS (Govt)** — [14416](tel:14416)

All free, confidential, 24/7.

## What it does

1. **Optional check-in** — 9 questions (PHQ-9, the standard depression screener), one at a time with a progress bar. Skippable if you just want to talk.
2. **Score + framing** — your score plus a plain-language interpretation. Not a diagnosis. The PHQ-9 Q9 (suicidal ideation) automatically escalates to "crisis" and surfaces helplines, regardless of total.
3. **Empathetic chat** — streaming, language-aware (English / Hinglish / Tanglish / Bhojpuri / Spanish / French). The bot reflects, validates, asks open questions. **Crisis-aware:** any keyword indicating self-harm or suicidal thoughts triggers an immediate helpline reminder, and the bot's behaviour shifts to crisis-routing for the rest of the conversation.
4. **Always-visible crisis banner** above the chat with helplines.

## Hard limits

The bot is instructed to NEVER:
- Diagnose ("you have X")
- Predict ("you'll feel better soon")
- Promise outcomes ("everything will be okay")
- Minimize ("others have it worse")
- Push religion / philosophy / solutions
- Claim to be a therapist or doctor

It IS instructed to:
- Listen actively
- Validate feelings
- Ask gentle open questions
- Match the user's tone and pace
- Route any crisis signal to a real helpline immediately

## Setup (local)

1. Get a free Groq key: https://console.groq.com/keys
2. Copy `.env.example` → `.env`, paste your key
3. Install: `pip install -r requirements.txt`
4. Run: `streamlit run app.py` → opens at http://localhost:8501

## Deploy to Streamlit Cloud

1. Push this folder to its own GitHub repo (`.env` is gitignored)
2. https://share.streamlit.io → New app → point at `app.py`
3. **Settings → Secrets → paste:** `GROQ_API_KEY = "gsk_..."`
4. Deploy. Sharable `*.streamlit.app` URL in ~2 min.

## Project layout

```
saath/
├── app.py             # router (intro → screening → results → chat)
├── prompts.py         # listener system prompts, severity overlays, language hints, greetings
├── screening.py       # PHQ-9 questions + scoring (Q9 = suicidal-ideation override)
├── crisis.py          # India helplines + keyword detector (en + hinglish + tanglish + es + fr)
├── engine.py          # Groq streaming wrapper (pure, no Streamlit)
├── styles.py          # calm blue/teal CSS + hero HTML
├── requirements.txt
├── .env.example
├── .gitignore
└── .streamlit/
    ├── config.toml
    └── secrets.toml.example
```

## Tech

- **Streamlit** — UI, chat, popovers, downloads
- **Groq** — Llama 3.3 70B for inference (free tier, very fast)
- **PHQ-9** — public-domain validated screener (Pfizer Inc., 2001)

## Limitations / things to know

- The crisis keyword detector is intentionally over-eager (false-positive bias). It will surface helplines for borderline phrases.
- Streaming responses depend on Groq's free-tier rate limits. If you hit a limit, give it a minute.
- Conversations are anonymous — no login, no server-side persistence. If you want to keep your chat, copy-paste it.
- This app does not replace therapy. If you're struggling, please call a helpline or see a counsellor.
