"""Layout pieces shared by a scheme's preview and every dashboard started from it.

Reads ``scheme.json`` from the folder this file sits in, so the same file works in the
scheme app (mounted from the artifact) and in a dashboard (copied into its code).
"""

import json
from datetime import datetime
from pathlib import Path

import streamlit as st

SCHEME = json.loads((Path(__file__).parent / "scheme.json").read_text())
NUMBERS = SCHEME.get("numbers", {})


def fmt_number(value: float, kind: str = "number", decimals: int | None = None) -> str:
    """Format a value as the scheme says: kind is "number", "money" or "percent"."""
    if kind == "percent":
        d = NUMBERS.get("percent_decimals", 1) if decimals is None else decimals
        return f"{value * 100:,.{d}f}%"
    d = NUMBERS.get("card_decimals", 0) if decimals is None else decimals
    suffix = ""
    if abs(value) >= NUMBERS.get("abbreviate_from", 10_000):
        for size, letter in ((1e9, "B"), (1e6, "M"), (1e3, "k")):
            if abs(value) >= size:
                value, suffix, d = value / size, letter, max(d, 1)
                break
    text = f"{value:,.{d}f}{suffix}"
    currency = NUMBERS.get("currency", "")
    return f"{text} {currency}".strip() if kind == "money" else text


def header(title: str, subtitle: str = "") -> None:
    st.title(title)
    if subtitle:
        st.caption(subtitle)


def kpi_row(cards: list[dict]) -> None:
    """cards: [{"label": ..., "value": ..., "kind": "money", "delta": optional float}]."""
    per_row = SCHEME.get("layout", {}).get("max_cards_per_row", 4)
    for start in range(0, len(cards), per_row):
        row = cards[start : start + per_row]
        for col, card in zip(st.columns(len(row)), row, strict=True):
            delta = card.get("delta")
            col.metric(
                card["label"],
                fmt_number(card["value"], card.get("kind", "number")),
                None if delta is None else fmt_number(delta, card.get("delta_kind", "percent")),
            )


def footer(source: str = "", updated_at: datetime | None = None) -> None:
    shown = SCHEME.get("footer", {})
    started_from = "" if SCHEME["name"] == "default" else f"{SCHEME['name']} {SCHEME['version']}"
    parts = []
    if source and shown.get("show_source", True):
        parts.append(f"Source: {source}")
    if updated_at and shown.get("show_updated_at", True):
        parts.append(f"Updated {updated_at:%Y-%m-%d %H:%M}")
    if started_from and shown.get("show_started_from", True):
        parts.append(f"Started from {started_from}")
    if parts:
        st.divider()
        st.caption(" · ".join(parts))
