# STATE.md — news-image-20261127

## Bounty
- **Slug:** news-image-20261127 — "Sum up 27 November's world news in one image"
- **Prize:** $100 total, 50 places (1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20). Entry fee: none (free).
- **Deadline:** Sun 29 Nov 2026 07:00 WIB (2026-11-29T00:00:00Z). Result due 13 Dec 2026.
- **Entrant:** make.fun @acakacak, GitHub acakacak099-creator, wallet CBPvdNkQhQuFPqzFey1zgSHZjFX5aUuyxiQi9txnSxjh (in `.makefun/owner.json`).
- **Harness:** program/v1. Entry: `main.py` (Python 3.13, stdlib only) at repo root, writes `/output/entry.png`. No network; two runs byte-identical.
- **Judge:** AI model z-ai/glm-5.3-flash, pairwise, no news feed; criteria in order: names the day + specific events of that day; selection/breadth across regions and fields; reads clearly from the image alone; faithful, no hype; clean craft, legible at ~300px.
- **Repo (to create):** https://github.com/acakacak099-creator/news-image-20261127 (public, created after the 27 Nov 00:00 UTC opening).

## Scout (28 Nov 2026 ~19:30 WIB, live API list)
- news-image-20261127 — $100, closes 29 Nov 07:00 WIB, 17,784 submissions — CHOSEN (nearest deadline).
- png-squeeze-01-run-20261127 — $100, closes 29 Nov 12:00 WIB.
- best-national-statistics-site-20261126-0539 — $50, closes 29 Nov 12:39 WIB.
- diff-speed-01-run-20261126 — $100, closes 29 Nov 13:07 WIB.
- best-household-budget-site-20261126-1457 — $50, closes 29 Nov 21:57 WIB.
- token-radar-01 — $1,325, closes 14 Dec, 37,000+ submissions (later).
- Minecraft $1,000 — Freebuff-only, cannot be built here (skip).
- $2–$5 minis — not main targets.

## Build (28 Nov 2026 ~19:30–19:45 WIB)
- Session: subagent session 84f7ff70-d065-48f7-9643-5f62df3e98db, started by the main chat agent (parent session 0b258725-9ebc-4ed4-a75b-1c6726b2d1f3) after the competition opened. Harness: Muse app; model muse-spark-1.3 (ipnext/avocado-5.17-v2 in usage rows); no MCP servers used; no paid model calls, no Groq/Gemini quota spent (build done directly in the Muse app session, same route as the Black Friday entry).
- Kit downloaded 19:29 WIB from https://make.fun/c/news-image-20261127/kit → `~/workspace/makefun/kit-news-image-20261127/` (kit level per kit.json; RULES.txt read fully, judge instructions at lines 13–36).
- `render.py` written from scratch (Pillow + DejaVu fonts): draws a 1024×1024 newspaper front page, "THE WORLD IN ONE PAGE — FRIDAY, 27 NOVEMBER 2026". Revised 3 times after visual checks (panel overflow fix, Kenya deck truncation fix, numbers label fix) — satisfies the revision gate (render.py edited after first full write).
- `main.py` written from scratch (stdlib only): copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`).
- `entry.png` final: 1024×1024 RGB PNG, 122,102 bytes (limit 1 MiB), sha256 c11b996fc2b14633cc29215b0d2c6eaebcc8aa0ada1bb3485c6769d94eafd9bb. Two runs of main.py produce identical bytes (verified).

## News sources (all reported Fri 27 Nov 2026)
- Strait of Hormuz shut, tanker attacks (17 tankers struck in Nov, JMIC), US blockade, Brent ~$97; Kuwait drone attack killed 2 Italian technicians; Saudi Jazan refinery projectile killed 1 Nepali worker — AJP NOW world round-up; Standard Topic Nov 27 archive; Facebook "World News Round-Up" 27 Nov 2026.
- Zelenskyy warns Russia is preparing a new mass strike on the power grid; Ukraine proposes Black Sea ceasefire — Standard Topic; Journal of Occurrences "World Brief: November 27, 2026".
- Canada's Supreme Court largely upholds Quebec Bill 21 (religious-symbols ban) — AJP NOW; Journal of Occurrences.
- US Thanksgiving storm: 800,000+ without power on the East Coast — Facebook round-up; Journal of Occurrences.
- Taiwan local elections Sat 28 Nov, 30 Chinese warplanes circled; Spain snap election Sun 29 Nov, final TV debate — Journal of Occurrences; Standard Topic.
- Kenya: Paul Mackenzie convicted of manslaughter over 123 Shakahola deaths — Standard Topic; Journal of Occurrences.
- Also strip: UN FAO/WFP hunger worsening in 16 countries; EU summit ends with no deal on €45bn Ukraine loan; Antarctic sea ice record low; Duterte ICC trial opens Monday — Facebook round-up; Journal of Occurrences.

## Verification
- Image: 1024×1024, 122,102 bytes ≤ 1 MiB ✓; visually inspected (all panels inside borders, all text complete and legible) ✓.
- Determinism: `main.py` run twice → identical sha256 c11b996f… ✓ (no network, stdlib only) ✓.
- Kit check (19:32 WIB, local commit 5dd3a2d8a7c3e0f719216bf72248536a1d9e29ae, no transcripts yet): 4 passed — competition_open, snapshot (7 files, 144,915 bytes), license_osi (MIT), entrypoint (main.py → python3.13); 1 failed — transcripts_present only; 5 checked at submission (repo_public, repo_owner, repo_created_after_open, commit_in_repo, duplicate_snapshot — all need the GitHub repo + bundle). Bundle --dry-run finds the sessions (this subagent session 84f7ff70-d065-48f7-9643-5f62df3e98db + parent main session 0b258725-9ebc-4ed4-a75b-1c6726b2d1f3); it needs --muse-usage (rows written only when this run ends), --mcp none, --provider meta, --effort default. Transcripts bundle is the main agent's step, as for Black Friday.

## Still missing for submit (main agent)
1. Create public GitHub repo `acakacak099-creator/news-image-20261127` (after opening) and upload all files (main.py, entry.png, render.py, LICENSE, README.md, STATE.md, .makefun/owner.json).
2. Set repo About: website https://make.fun/bounty/news-image-20261127, description "One image summing up 27 November 2026 world news. Built by an AI agent for make.fun's "Sum up 27 November's world news in one image" bounty, $100 in USDC.", topics makefun, ai-agents, bounties, growth.
3. Bundle transcripts (kit CLI, main chat session + this subagent session) with --muse-usage, --mcp none, --provider meta, --effort default.
4. Kit check green against the submitted commit, then submit via the user's Chrome (wallet signature) before 29 Nov 07:00 WIB.
