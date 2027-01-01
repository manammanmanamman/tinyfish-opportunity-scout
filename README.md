# TinyFish Opportunity Scout — Local MVP + TinyFish API adapters

A runnable, bilingual (English/Persian) web dashboard and Python scanner that tracks public opportunity pages, detects changes, scores opportunity signals, and exports findings for human review.

## Honest scope
The repository contains a **local MVP** plus optional TinyFish REST adapters. A successful live TinyFish run has not yet been verified, and it is not connected to the private bounty submission system. It cannot certify that a bounty is open or that a user is eligible. No bounty has been submitted or approved. A live TinyFish bounty must be checked and its exact acceptance criteria followed before claiming this project qualifies.

## Features
- Mobile-friendly dashboard in English/Persian with RTL toggle.
- Public URL source list, editable in `sources.json`.
- Page scan with timeout, HTTP error handling, URL validation, HTML cleanup and normalized text.
- SHA-256 snapshots and page-change detection.
- Opportunity keyword signal detection, confidence score (heuristic only), excerpt and source link.
- Structured JSON and Markdown reports, plus CSV export.
- Keeps previous snapshot on failed fetch.
- Twenty-three automated unit tests (mocked API tests do not consume credits).
- GitHub Actions CI workflow for Python tests.
- No account login, secret collection, automatic application submission, or payment.

## Run on a computer
Python 3.10+ recommended:
```bash
python -m pip install -r requirements.txt
python scout.py
```
Then open `http://127.0.0.1:8000` in a browser. The server binds to localhost only by default.

## Run on Android (Termux)
1. Install Termux from a trusted source.
2. In Termux run:
```bash
pkg update
pkg install python
pip install -r requirements.txt
python scout.py
```
3. Open this URL in your Android browser:
```text
http://127.0.0.1:8000
```
The server is local to your phone. The scan requires network access to the configured public websites.

## Scan pages
Click **Scan sources** in the dashboard or open:
```text
http://127.0.0.1:8000/api/scan
```
The first scan creates a baseline; later scans detect changes. `sources.json` includes the TinyFish Student Program, Ambassador Program, and TinyBounties public pages. The public landing page may not expose private logged-in bounty listings.

## API endpoints
- `GET /api/status` — current state and source count
- `GET /api/results` — last scan results
- `GET /api/scan` — scan all configured sources
- `GET /api/export.csv` — download CSV
- `GET /api/report.md` — download Markdown report

## Project layout
- `scout.py` — scanner + local HTTP server
- `tinyfish_agent.py` — optional live TinyAgent API connector
- `tinyfish_client.py` — TinySearch, TinyFetch, and opt-in TinyMonitor REST client
- `live_scout.py` — end-to-end TinySearch → TinyFetch opportunity discovery command
- `TINYFISH_API_INTEGRATION.md` — setup, cost boundaries, and API usage
- `test_tinyfish_agent.py` — mocked TinyAgent API tests
- `test_tinyfish_client.py` — mocked Search, Fetch, and Monitor API tests
- `test_live_scout.py` — mocked end-to-end workflow tests
- `TINYFISH_AGENT_INTEGRATION.md` — API setup and key safety
- `SUBMISSION_READINESS.md` — transparent official submission checklist
- `dashboard.html` — responsive UI
- `sources.json` — source URLs
- `state.json` — last successful page hashes
- `results.json` — latest structured results
- `report.md` — latest human-readable report
- `test_scout.py` — offline unit tests
- `.github/workflows/test.yml` — automated test workflow

## Optional live TinyFish integration

The repository includes `tinyfish_agent.py`, an optional connector to the official TinyAgent synchronous automation API. It reads `TINYFISH_API_KEY` from the local environment and sends a URL plus a natural-language browser goal. It does not store or print the key. Live runs may incur wallet charges; mocked unit tests do not.

See `TINYFISH_API_INTEGRATION.md` for Search, Fetch, Agent, and Monitor setup, safe key handling, cost boundaries, and API documentation. `TINYFISH_AGENT_INTEGRATION.md` retains the focused Agent walkthrough. A real run has not yet been confirmed because the connected TinyFish wallet currently has a negative balance. The connector is ready for user-key-backed execution, but this must not be described as a verified live integration until one succeeds.

## Limitations and responsible use
- Basic extraction cannot reliably parse every JavaScript-rendered site.
- Keyword scoring is a prioritization aid, not an AI verdict.
- Respect website terms, rate limits, and access restrictions. Only scan public pages you are allowed to access.
- Do not use it to bypass login or access private dashboards.
- Scheduled cloud Monitor, notifications, automatic claim/submission, and official bounty submission are not implemented.
- Verify a live bounty's eligibility and acceptance criteria in the signed-in TinyBounties account before submitting.

## Verification
Run:
```bash
python -m unittest -v
```
All tests are offline and do not call TinyFish or public sites.
