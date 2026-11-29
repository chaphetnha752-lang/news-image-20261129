# World News in One Image — 29 November 2026

Entry for the make.fun bounty **"Sum up 29 November's world news in one image"**
(https://make.fun/bounty/news-image-20261129) — $100 reward, 50 places paid,
deadline 07:00 Tue 1 Dec 2026 (Vietnam time).

## What it does

`main.py` reads the day's news from `news.json` (bundled in this repo, no
network) and draws a 1024×1024 infographic with Pillow: a navy header with
the title and date, six numbered world-news stories with colour-coded tags,
and a sources footer. It writes the image to `/output/entry.png`.

## Run it

```bash
pip install -r requirements.txt
python3 main.py
# Wrote /output/entry.png (1024x1024, 99050 bytes)
```

Python 3.13 is the bounty target; tested here on Python 3.12.3 + Pillow
10.2.0 (code uses only stable Pillow APIs). `OUTPUT_PATH` env var can
override the output location. If `/output` is not writable the program
falls back to `./output/entry.png` next to `main.py`.

## Verify it

```bash
python3 main.py && sha256sum /output/entry.png > /tmp/run1.sha
python3 main.py && sha256sum /output/entry.png > /tmp/run2.sha
diff /tmp/run1.sha /tmp/run2.sha   # must print nothing (identical bytes)
python3 -c "from PIL import Image; im = Image.open('/output/entry.png'); print(im.format, im.size)"
# PNG (1024, 1024) — under the 1 MiB / 1024×1024 limits
```

Verified: two runs produce the same SHA-256
`cfcb5d093646f50764cca6017e6ab9e6a9e33ab8cc5210fe4bf6718caececf3b`,
1024×1024 PNG, 99,050 bytes.

## Files

- `main.py` — the program (repo root, as the bounty requires)
- `news.json` — the six stories of 29 Nov 2026 + sources (offline data)
- `requirements.txt` — Pillow
- `preview.png` — a copy of the generated image for quick viewing
  (not used by the program)
- `BUILD_LOG.md` — step-by-step build log (for the submission transcript)

## The six stories (29 Nov 2026)

1. **Spain** — Spain votes in snap election as far right eyes first
   government role
2. **Middle East** — Pakistan sends troops to Saudi Arabia as Houthi
   attacks continue
3. **Energy** — Two oil tankers hit mines and catch fire in Strait of
   Hormuz
4. **Ukraine** — Russia says it downed 1,246 Ukrainian drones overnight
5. **Afghanistan** — Blast near school in eastern Afghanistan kills 10,
   wounds 110
6. **Disaster** — Magnitude 6.2 earthquake strikes Russia's Kamchatka
   Peninsula

Sources: Reuters / BBC / NDTV / Al Jazeera wires via Yeni Safak, NDTV and
OneTurn day summaries for 29 Nov 2026 (see `news.json` → `sources`).

## Submission — steps still missing (NOT done by this build)

1. **GitHub account + public repo**: create a repo under an OSI-approved
   license (e.g. MIT), put `main.py`, `news.json`, `requirements.txt` and
   this README at its root. The repo must be created after the bounty
   opened (28 Nov 2026).
2. **make.fun account**: sign up at https://make.fun/ — sign-in is by
   Solana wallet (not Gmail). A Solana wallet (e.g. Phantom/Solflare)
   must be created by the account owner; the seed phrase must never be
   shared with anyone, including the agent.
3. **Submit on make.fun**: submit the repo URL + the AI agent transcripts
   of the sessions that built it (this `BUILD_LOG.md` is the record to
   base the transcript on). Last submission before the deadline counts.
4. **Claim**: if the entry places in the top 50, claim the USDC from the
   bounty's on-chain escrow to the linked Solana wallet.

No fee was paid, no account or wallet was created during this build.
