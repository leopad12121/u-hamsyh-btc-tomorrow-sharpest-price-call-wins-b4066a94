#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — the entry program.

A two-sentence call for Bitcoin tomorrow (Dec 9, 2026): $50,000 on the
quantum-panic rebound, dead on a close below $45,000. Anchored to live
CoinGecko data fetched 2026-12-08 00:03 UTC: BTC $47,423, 24h change
+2.26%, 24h volume $48.2B, 24h range $45,875-$48,653. Context (Nikkei,
CoinEdition, Cointelegraph, Dec 7-8): BTC crashed from over $60,000
Wednesday to a $40,875 Saturday low on the NSA post-quantum warning plus
AI-breakthrough rumors, then rebounded ~19% to $48,700 Monday after
Anthropic and OpenAI said their encryption findings pose no immediate
threat. Wednesday Dec 9 brings the Fed decision (25bp hike expected,
CME FedWatch unanimous odds). $50,000 is the analyst-cited bullish
trigger; a close below $45,000 is the bearish trigger (CoinEdition).
The call was picked from 8 drafted candidates against the judge brief
(on-subject, concrete checkable invalidation, committed direction,
coherent thesis, catalyst that can move BTC in 24h) and revised once.

Deterministic: the same call on every run. Python 3.13 stdlib only,
no network, no input files.
"""

import os
from pathlib import Path

TEXT = (
    "Bitcoin hits $50,000 tomorrow: the $40,875 quantum-panic low is in "
    "after Anthropic and OpenAI said their encryption findings pose no "
    "immediate threat, and the rebound has carried BTC to $47,423 into "
    "Wednesday's Fed decision. Wrong if BTC closes below $45,000 — "
    "rebound dead."
)


def write_entry() -> Path:
    """Write the entry to $MAKEFUN_OUTPUT_DIR/entry.txt, gated 1-280 chars."""
    text = TEXT.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} chars, must be 1-280")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != text:
        raise ValueError("entry.txt round-trip mismatch")
    print(f"wrote {target} ({len(text)} chars)", flush=True)
    return target


if __name__ == "__main__":
    write_entry()
