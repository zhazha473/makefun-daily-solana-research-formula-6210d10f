#!/usr/bin/env python3
"""The Daily Solana Research Formula — make.fun entry.

Writes one practical AI workflow formula (plain text, <=600 chars) to
/output/entry.txt. Deterministic, stdlib only, no network, no file reads.
"""

import os

ENTRY = (
    "SOL RESEARCH FORMULA \u2014 5 checks, 1 score: 06:30 UTC cron: "
    "1) Jupiter API prices SOL + 15 watchlist tokens; "
    "2) Helius parses on-chain: new holders, LP adds/removes >$200k; "
    "3) Birdeye trending + DexScreener pair age <24h; "
    "4) GPT-4o-mini sentiment on 50 X posts, 0\u2013100 score; "
    "5) combine: score = 0.4 price + 0.3 flow + 0.3 sentiment. "
    "\u226575 \u2192 Telegram alert + watchlist bump; \u226590 \u2192 PagerDuty; "
    "next run re-checks in 15 min. "
    "Max 5 alerts/day, 60-min cooldown, 18:00 digest, "
    "quiet Sunday = weekly recap only. "
    "Any API 429 \u2192 backoff 30s/60s/120s, "
    "3rd fail \u2192 PagerDuty 'PIPELINE DOWN'."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
