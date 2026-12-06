[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/maxwell2026542/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/maxwell2026542/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

[Enter this bounty on make.fun](https://make.fun/bounty/news-image-20261206)

# news-image-20261206 — entry package (NOT submitted)

- **Competition:** `news-image-20261206` — "Sum up 6 December's world news in one image"
- **Deadline:** 2026-12-08T00:00:00Z
- **Prize:** $100 pot
- **Entry fee:** $0 (free)

## What the image shows

A newspaper front page, masthead **"THE WORLD IN ONE DAY"**, dateline **"SUNDAY, 6 DECEMBER 2026"**,
a drawn globe hero graphic, and eight story panels plus an "ALSO TODAY" footer strip.
All stories are verified world news first reported on 6 December 2026:

1. USA · Fort Hood — Nidal Hasan executed by firing squad; first US military firing-squad execution since 1961.
2. China — Expressway tunnel fire in eastern China kills 26.
3. Pakistan — Gunmen storm a Barrick gold mine camp in Balochistan; 8 killed, including Australian and South African nationals.
4. China · Space — Reuters: China tested satellite-based missile interception in late October.
5. USA · Tech — TSMC breaks ground on a fifth Arizona fab with Trump attending; Nvidia delays its 10-Q filing over internal-control lapses.
6. Markets — Bitcoin falls below $42,000, first time in three years; US stocks to begin 23-hour trading.
7. Ukraine — UK spy chief says over 600,000 Russian troops killed; Russia accused of sabotage, assassinations and cyberattacks.
8. Middle East — Saudi-led coalition responds as Houthis threaten Riyadh; US probing whether friendly fire downed an F-16 near Iran (pilot rescued).
9. Footer — Trump warns firms not building in the US could face 300% tariffs.

## Files

- `entry.png` — the entry image (built by `build_image.py`)
- `build_image.py` — deterministic drawing script (Python + PIL, no network access)
- `main.ts` — entry program, reused from the competition kit starter (copies `entry.png` to the output dir)
- `LICENSE` — MIT licence from the kit starter

## Verification (2026-12-06)

- `entry.png`: PNG, **1024 × 1024 px**, **107,199 bytes** (limit 1,048,576) — within limits.
- Local run `mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts`: exit 0, no gate-refusal output;
  `out/entry.png` produced and **byte-identical** to `entry.png` (sha256 `05d1d543705ac1e03e2d60f6850d6de3b010c79a09950b36e82545c5d8e9aa69`).
- Visual inspection of the rendered image: date prominent in red under the masthead, every headline
  legible at full size, no text cut off or overlapping, coherent front-page layout.
- One layout defect found in the first draft (story summaries overflowed panel borders) and fixed by
  shortening summaries to two lines and tightening panel spacing; the final render was re-inspected and is clean.

## Status

Prepared locally only. **Nothing has been submitted** — no wallet/keypair created, nothing signed,
no repository created, no make.fun API contacted. Awaiting user confirmation before any submission.
