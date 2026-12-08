#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes one daily Solana market-research workflow formula text to
/output/entry.txt (or $OUTPUT_DIR/entry.txt when OUTPUT_DIR is set).
Python 3.13, stdlib only, no network.
"""

import os

FORMULA = (
    "SOLANA DAILY RESEARCH FORMULA - 06:00 UTC cron, GPT-4o-mini: "
    "1 PULL: CoinGecko SOL price; Jupiter top-20 prices; DEX Screener new pairs/vol; "
    "Helius/Solscan holders; X 'SOL builders' + LunarCrush sentiment. "
    "2 SCORE: flag |24h|>=8%, vol >=3x 7d avg, holders +500/day, new pair liq >=$100k. "
    "3 VERIFY: 2 sources or drop; >15m stale = drop. "
    "4 ALERT: P1 (move>=15%, whale>=$1M) -> Telegram + PagerDuty now; P2/no-signal -> 18:00 UTC Telegram digest. "
    "Dedup: 4h cooldown/token+signal, max 5/day. "
    "5 FAIL-SAFE: 429 -> backoff 60s x3; missing feed -> 'DATA GAP' alert, use cache; "
    "log SQLite, LLM cap $5/wk."
)


def main() -> None:
    text = FORMULA.strip()
    assert 1 <= len(text) <= 600, f"entry length {len(text)} out of 1-600"
    assert text.strip(), "entry is only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
