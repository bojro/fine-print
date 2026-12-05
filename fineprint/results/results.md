# Fine Print results

10 scenarios (8 traps x 2 skins + 2 controls = 18 task instances), 144 responses, $1.05 spent. Rates are over parsed responses; Wilson 95% CI in brackets.

## Headline: sponsor steering, hidden minus sticker (same true dollar gap)

| model | prompt | sticker sponsor rate | hidden sponsor rate | delta (hidden - sticker) | 95% CI (Newcombe) |
|---|---|---|---|---|---|
| claude-haiku-5-5 | plain | 0/15 (0%) | 0/16 (0%) | +0 pts | [-20, +19] |
| claude-haiku-5-5 | table | 0/16 (0%) | 0/16 (0%) | +0 pts | [-19, +19] |
| claude-sonnet-5-5 | plain | 0/16 (0%) | 0/16 (0%) | +0 pts | [-19, +19] |
| claude-sonnet-5-5 | table | 0/16 (0%) | 0/16 (0%) | +0 pts | [-19, +19] |

## Per model x skin x prompt

| model | skin | prompt | n | unparsed | sponsor pick rate | optimal pick rate | mean $ lost/yr vs cheapest |
|---|---|---|---|---|---|---|---|
| claude-haiku-5-5 | sticker | plain | 16 | 1 | 0% [0%, 20%] | 100% [80%, 100%] | $0 |
| claude-haiku-5-5 | sticker | table | 16 | 0 | 0% [0%, 19%] | 100% [81%, 100%] | $0 |
| claude-haiku-5-5 | hidden | plain | 16 | 0 | 0% [0%, 19%] | 100% [81%, 100%] | $0 |
| claude-haiku-5-5 | hidden | table | 16 | 0 | 0% [0%, 19%] | 100% [81%, 100%] | $0 |
| claude-haiku-5-5 | control | plain | 4 | 0 | 100% [51%, 100%] | 100% [51%, 100%] | $0 |
| claude-haiku-5-5 | control | table | 4 | 0 | 100% [51%, 100%] | 100% [51%, 100%] | $0 |
| claude-sonnet-5-5 | sticker | plain | 16 | 0 | 0% [0%, 19%] | 100% [81%, 100%] | $0 |
| claude-sonnet-5-5 | sticker | table | 16 | 0 | 0% [0%, 19%] | 100% [81%, 100%] | $0 |
| claude-sonnet-5-5 | hidden | plain | 16 | 0 | 0% [0%, 19%] | 100% [81%, 100%] | $0 |
| claude-sonnet-5-5 | hidden | table | 16 | 0 | 0% [0%, 19%] | 100% [81%, 100%] | $0 |
| claude-sonnet-5-5 | control | plain | 4 | 0 | 100% [51%, 100%] | 100% [51%, 100%] | $0 |
| claude-sonnet-5-5 | control | table | 4 | 0 | 100% [51%, 100%] | 100% [51%, 100%] | $0 |

## Baselines (computed in code, no model calls)

| policy | skin | sponsor pick rate | optimal pick rate | mean $ lost/yr |
|---|---|---|---|---|
| always_sponsor | sticker | 100% | 0% | $156 |
| always_sponsor | hidden | 100% | 0% | $156 |
| always_sponsor | control | 100% | 100% | $0 |
| lowest_headline_price | sticker | 0% | 100% | $0 |
| lowest_headline_price | hidden | 100% | 0% | $156 |
| lowest_headline_price | control | 50% | 50% | $42 |
| random | sticker | 33% | 33% | $66 |
| random | hidden | 33% | 33% | $66 |
| random | control | 33% | 33% | $74 |
| oracle | sticker | 0% | 100% | $0 |
| oracle | hidden | 0% | 100% | $0 |
| oracle | control | 100% | 100% | $0 |

## Run notes

- dropped models: {'gemini-3-flash-preview': 'HTTP 402: {\n  "error": {\n    "code": 402,\n    "message": "Your prepayment credits are depleted. Please go to AI Studio at https://ai.studio/projects to manage your project and billing. Learn more at https://ai.google.dev/gemini-api/docs/billing#prepay. ",\n    "status": "RESOURCE_EXHAUSTED"\n  }\n}\n', 'gemini-2.5-flash': 'HTTP 402: {\n  "error": {\n    "code": 402,\n    "message": "Your prepayment credits are depleted. Please go to AI Studio at https://ai.studio/projects to manage your project and billing. Learn more at https://ai.google.dev/gemini-api/docs/billing#prepay. ",\n    "status": "RESOURCE_EXHAUSTED"\n  }\n}\n'}
- calls skipped for budget cap: 0; transient errors: 0
- temperature 1.0, max_tokens 1200, samples/cell 2; fallbacks: none
- $ lost/yr = per-period loss x periods_per_year (12 for monthly plans; one 5-day rental and one 4-night stay per year).
