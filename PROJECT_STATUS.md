# Build and verification log

## 2027-01-01 update

- Repository remains public and independent from WorkTime Manager. Existing scanner, bilingual RTL dashboard, snapshots, heuristic signal scoring, reports, and original tests were preserved.
- Added `tinyfish_agent.py` for the official TinyAgent synchronous API.
- Added `tinyfish_client.py` for TinySearch, TinyFetch, and TinyMonitor lifecycle endpoints.
- Added `live_scout.py`, an end-to-end TinySearch → TinyFetch public opportunity discovery workflow. It fetches source pages for human review and does not submit or claim bounties.
- Added mocked API and workflow tests. The successful CI run on commit `d2202464a6931d369098e82ac4c173996ebbd926` ran all 23 tests and returned OK: https://github.com/manammanmanamman/tinyfish-opportunity-scout/actions/runs/53112209530
- Updated README, API integration guide, and submission readiness checklist.
- Current official TinyFish Student page says bounties are published monthly, the board is shared with the Ambassador program, submissions go through the TinyBounties dashboard, and LinkedIn and X posts are required. The current exact bounty brief remains behind sign-in.
- The old 17 November 2026 date is historical and expired; it is not treated as a current submission deadline.
- TinyFish wallet read on 2027-01-01: USD -0.744. Browser automation failed to start because of this negative balance. Agent is metered at USD 0.016/step and Monitor at USD 0.005/run for this account. Search and Fetch have a free Hobby allowance in the official docs; public research calls were available during this session.
- No scheduled Monitor was created; creating one would incur recurring usage and requires explicit approval of target and cadence.
- Not verified: real API-key-backed TinyAgent execution, account-specific current bounty claim, current brief acceptance criteria, public deployed demo, official submission, approval, or reward.
- Next technical action: run the free-allowance Search → Fetch workflow using the user's own local API key if available, then evaluate the returned exact live bounty brief. Do not start paid Agent/Monitor execution until the wallet can run it and the cost is understood.
