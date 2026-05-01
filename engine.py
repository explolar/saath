"""Thin Groq client wrapper — streaming completions.

Pure Python; no Streamlit dependency. Initialise once with `init_client(api_key)`,
then iterate `stream_groq`.
"""

from typing import Iterator
from groq import Groq

_MAX_TOKENS = 400
_client: Groq | None = None


def init_client(api_key: str) -> None:
    global _client
    _client = Groq(api_key=api_key)


def _ensure_client() -> Groq:
    if _client is None:
        raise RuntimeError("Groq client not initialised. Call init_client(api_key) first.")
    return _client


def stream_groq(messages: list[dict], model: str, temperature: float = 0.7,
                max_tokens: int = _MAX_TOKENS) -> Iterator[str]:
    """Streaming completion. Yields content deltas as they arrive."""
    stream = _ensure_client().chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens,
        stream=True,
    )
    for chunk in stream:
        delta = chunk.choices[0].delta.content
        if delta:
            yield delta
