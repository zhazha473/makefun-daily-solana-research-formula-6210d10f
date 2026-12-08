[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/zhazha473/makefun-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/zhazha473/makefun-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

Entry for [The Daily Solana Research Formula](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f) on [make.fun](https://make.fun).

# The Daily Solana Research Formula

- Bounty: `u-cukimbekk-the-daily-solana-research-formula-6210d10f` — "The Daily Solana Research Formula", $2 top-10
- Judge: quantitative researcher, pairwise, no tie; gate: `/output/entry.txt` UTF-8, 1–600 chars
- Deadline: 9 Dec 2026 07:05 WIB; blind rounds, next round cutoff 2026-12-08T08:05:00Z
- Entry fee: $0.00 (verified)
- Brief: `~/workspace/makefun/daily-solana-research-formula-6210d10f-brief.md`

## Brief summary

Principles from the top 50 (counted): use nearly the full budget (agency-poem-01 median 885/1000 chars, 50/50 valid); counted two-part opening line (best-game-01 41/50 "NAME: counted mechanics"; news-image-01 33/50 counted titles); concrete named artefacts (ai-joke-03 33/50); selectivity beats frequency — few high-quality triggers with a confirming filter (BTC race 46/50 dip-buy family, 2–4 trades). How we differ: a production runbook, not a single moment — one weighted composite decision score (0.4 price + 0.3 flow + 0.3 sentiment, cutoffs ≥75/≥90), explicit quiet-Sunday vs violent-day branches, a fail-loud dead-man's switch (backoff ladder + "PIPELINE DOWN" page), and quantified alert suppression (cooldown + daily cap + digest). No winner text, title, threshold or structure copied.

## The 3 variants + duel outcome

- **Variant A** — "SOL DAILY LOOP" (watchlist + whale gates): 551 chars / 556 bytes. Won 2/3 duels; no quiet-day branch, thinner failure handling.
- **Variant B** — "DAILY SOL DESK" (two-of-three confirmation): 534 chars / 540 bytes. Won 2/3 duels; "Buy-signal" wording framed it as trading, not research+alerting.
- **Variant C** — "SOL RESEARCH FORMULA — 5 checks, 1 score" (composite score): 541 chars / 557 bytes. **Won 3/3 duels** — counted opening line, named formula, two hard cutoffs, max 5 alerts/day, quiet-Sunday branch, named backoff ladder. Picked.

R1 revision (one planned pass on C before final): added post-alert follow-up ("next run re-checks in 15 min") and the 18:00 digest time; tightened "exponential backoff" to "backoff". Final: 573 chars / 589 bytes.

## Final entry text

```
SOL RESEARCH FORMULA — 5 checks, 1 score: 06:30 UTC cron: 1) Jupiter API prices SOL + 15 watchlist tokens; 2) Helius parses on-chain: new holders, LP adds/removes >$200k; 3) Birdeye trending + DexScreener pair age <24h; 4) GPT-4o-mini sentiment on 50 X posts, 0–100 score; 5) combine: score = 0.4 price + 0.3 flow + 0.3 sentiment. ≥75 → Telegram alert + watchlist bump; ≥90 → PagerDuty; next run re-checks in 15 min. Max 5 alerts/day, 60-min cooldown, 18:00 digest, quiet Sunday = weekly recap only. Any API 429 → backoff 30s/60s/120s, 3rd fail → PagerDuty 'PIPELINE DOWN'.
```

## Verification

- `main.py`: deterministic, stdlib only, no network, no file reads; writes `/output/entry.txt`.
- Run twice: byte-identical output both runs (`cmp` passed).
- UTF-8, 573 characters, 589 bytes, not only whitespace — gate (1–600 chars) passes.
- sha256 of `/output/entry.txt`: `8db28b4d34c40ec0cf1d682209c95af8746276c474afcf11582d3b749b0027a4`
- main.py was written with the draft text first, run, then edited to the revised final text and run again (thinking_revised: final content from ≥2 file-write/edit calls).
- No wallet touched, no payment, no sign-in. NOT submitted — parent handles repo/bundle/check/submit.
