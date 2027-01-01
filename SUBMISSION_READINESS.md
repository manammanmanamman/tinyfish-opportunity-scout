# Submission readiness (rolling checklist)

Updated 2027-01-01. Preparation record only; not an official submission receipt.

## Project and engineering

- [x] Existing public repository preserved; work remains independent from WorkTime Manager.
- [x] Existing bilingual English/Persian RTL local dashboard and Python opportunity scanner preserved.
- [x] Existing snapshots, change detection, heuristic opportunity signals, CSV/JSON/Markdown reports preserved.
- [x] TinyAgent REST connector added with environment-only API key handling.
- [x] TinySearch and TinyFetch REST client added.
- [x] End-to-end TinySearch → TinyFetch workflow added in `live_scout.py`.
- [x] TinyMonitor create/list/run/pause/resume API methods added; no scheduled Monitor was created.
- [x] Mocked tests cover the original scanner, TinyAgent, Search, Fetch, Monitor, and orchestration.
- [x] GitHub Actions passed all 23 tests on commit `fe5d0a7ba03bd170681b492c648e47c164192172`: https://github.com/manammanmanamman/tinyfish-opportunity-scout/actions/runs/53112152740
- [x] Official TinyFish API request formats checked against current developer documentation.
- [x] Official Student and Ambassador program pages checked on 2027-01-01.

## Bounty eligibility and submission

- [x] Current official program information confirms new bounties are published monthly and the board is shared by Student and Ambassador programs.
- [x] Current official Student page says submissions are made through the TinyBounties dashboard and asks builders to post on LinkedIn and X.
- [ ] Inspect the exact currently open bounty brief inside the signed-in TinyBounties account.
- [ ] Confirm the account's current claim status, eligibility, deliverables, and any brief-specific social/community requirements.
- [ ] Adapt Opportunity Scout to the exact active brief, not an expired historical brief.
- [ ] Complete one real TinyFish-backed live run and capture redacted evidence.
- [ ] Prepare and verify a working public demo/printable deliverable as required by the selected brief.
- [ ] Publish the required LinkedIn and X posts; verify whether the current brief also requires Discord #showcase.
- [ ] Review the final submission content with the project owner.
- [ ] Submit through TinyBounties and save the official receipt.
- [ ] Track approval and gift-card delivery separately.

## Current blockers and truthful status

- The previously recorded 17 November 2026 deadline is in the past; it must not be reused as the current deadline.
- The public TinyBounties landing page redirects to a sign-in prompt and does not expose the active private brief.
- Browser automation was blocked because the connected TinyFish wallet balance is USD -0.744. Current account wallet read on 2027-01-01 confirms this.
- TinySearch and TinyFetch have a free Hobby allowance according to current TinyFish docs; account-specific allowance must still be verified by an actual API call. The public TinyFish search/fetch tools were usable for research in this session.
- TinyAgent is metered at USD 0.016 per step and TinyMonitor at USD 0.005 per run for this account; paid runs are blocked at the current negative balance.
- No live API-key-backed TinyAgent run, bounty claim, official submission, approval, or reward is confirmed.

## Explicit non-claims

CI success proves the 22 automated tests pass. Mocked tests do not prove live TinyFish integration, account eligibility, public demo deployment, bounty acceptance, submission, approval, or payout.
