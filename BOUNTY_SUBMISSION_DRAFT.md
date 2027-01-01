# TinyFish Opportunity Scout — Submission Draft

**Submission state:** Prepared draft only; not submitted to TinyBounties.  
**Project status:** Public GitHub repository; local MVP demonstration.  
**Repository:** https://github.com/manammanmanamman/tinyfish-opportunity-scout  
**Latest known CI run:** https://github.com/manammanmanamman/tinyfish-opportunity-scout/actions/runs/52957397836

## Short description
TinyFish Opportunity Scout is a bilingual (English/Persian RTL), mobile-friendly local dashboard and Python scanner that watches configured public opportunity pages, detects page changes, highlights keyword-based opportunity signals, and exports results for human review.

## What is included
- Python scanner and localhost dashboard
- TinySearch → TinyFetch live opportunity discovery workflow (`live_scout.py`)
- TinyAgent API connector (`tinyfish_agent.py`) for goal-driven browser automation
- TinySearch, TinyFetch, and opt-in TinyMonitor REST client (`tinyfish_client.py`), requiring a user-provided local API key
- Configurable public source list
- URL validation, timeouts, HTTP error handling, HTML cleanup
- SHA-256 change detection and preserved last successful snapshot
- Heuristic keyword signals and confidence score (not an AI verdict)
- JSON, Markdown, and CSV output
- API endpoints for status, results, scanning, and exports
- Twenty-three automated tests and GitHub Actions CI

## How to run
Install Python 3.10+ and dependencies:
```bash
python -m pip install -r requirements.txt
python scout.py
```
Then open http://127.0.0.1:8000 .

On Android, use Termux with Python and the same commands. See README.md for detailed instructions.

## Verification

A TinyFish Agent connector and mocked API tests have since been added. Latest successful CI run for the Search → Fetch workflow: https://github.com/manammanmanamman/tinyfish-opportunity-scout/actions/runs/53112152740. All 22 automated tests passed. This still does not prove a real API-key-backed TinyFish run. Current live browser inspection was blocked before start by the TinyFish wallet's negative balance.
The verified GitHub Actions run for commit `fe5d0a7ba03bd170681b492c648e47c164192172` completed successfully and passed all 23 automated tests. This verifies the tested Python unit behavior only; it is not a live-site, Android-device, or bounty-acceptance test.

## Limitations and disclosure
- Local MVP plus Search/Fetch/Agent/Monitor API adapters. Live API-key-backed execution remains unverified; no scheduled Monitor has been created.
- No automated notifications or official bounty submission.
- Page extraction can miss JavaScript-only content.
- Signal scoring is heuristic and requires human review.
- No claim is made that this project meets any particular bounty's criteria until an active bounty and its exact requirements are reviewed.

## Official submission checklist
- [ ] Confirm an active bounty is visible and claimable in the logged-in TinyBounties account.
- [ ] Read its exact scope, deliverables, and acceptance criteria.
- [ ] Adapt the project only where required by those criteria.
- [ ] Review the final submission text and evidence with the project owner.
- [ ] Submit through the official platform and save the confirmation/receipt.
- [ ] Track approval/reward separately; submission is not approval.

**This document is a submission preparation draft, not proof of an official submission.**
