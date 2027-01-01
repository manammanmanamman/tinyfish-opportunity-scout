# TinyFish API integration

Opportunity Scout now contains a small REST client for TinySearch, TinyFetch, and TinyMonitor in addition to the existing TinyAgent connector.

## Components

- `tinyfish_client.py`: authenticated REST methods for Search, Fetch, and Monitor lifecycle.
- `tinyfish_agent.py`: goal-driven TinyAgent browser automation.
- `test_tinyfish_client.py` and `test_tinyfish_agent.py`: mocked tests; no network calls or credits consumed.

## Local setup

Install dependencies and set the API key in your shell environment. Never paste the key into the dashboard, source files, screenshots, public issues, or commits.

```bash
python -m pip install -r requirements.txt
export TINYFISH_API_KEY="YOUR_OWN_KEY"
```

On Windows PowerShell use:

```powershell
$env:TINYFISH_API_KEY="YOUR_OWN_KEY"
```

## API methods

```python
from tinyfish_client import search_web, fetch_pages

hits = search_web(
    "open student builder bounties",
    purpose="Find currently open official TinyFish opportunities",
    include_domains="tinyfish.ai,tinybounties.com",
)
urls = [item["url"] for item in hits.get("results", [])[:5]]
pages = fetch_pages(urls, purpose="Read official opportunity briefs", format="markdown", ttl=0)
```

TinyAgent:

```bash
python tinyfish_agent.py "https://tinybounties.com/" "Inspect the visible bounty board. Report open opportunities and criteria. Do not claim or submit anything."
```

## Monitors are opt-in

`create_monitor` creates a scheduled service and immediately captures a baseline. Monitor runs are billed at the account's current rate and can continue to incur charges on schedule. Do not create a Monitor unless the account owner has approved the exact target, schedule, purpose, and cost. `run_monitor` also triggers a run. `set_monitor_status` can pause or resume a monitor.

Example (do not execute without approval):

```python
from tinyfish_client import create_monitor
created = create_monitor(
    "search",
    {"query": "new TinyFish student bounties", "result_limit": 5},
    "0 9 * * 1",
    name="Weekly TinyFish bounty check",
    purpose="Detect newly published open bounty briefs",
)
```

## Current verification limits

The mocked CI tests validate request construction, parameter validation, and response handling only. They do not prove a live API call. A real TinyAgent run has not been verified. As of 2027-01-01, the connected TinyFish wallet reports a negative balance of USD 0.744; paid Agent/Monitor runs are blocked until the balance is restored. TinySearch and TinyFetch have a free Hobby allowance, but account-specific API access and quotas must still be confirmed by a real request.

## Official API references

- Search: https://docs.tinyfish.ai/tinysearch/api/search
- Fetch: https://docs.tinyfish.ai/tinyfetch/api/fetch
- Agent: https://docs.tinyfish.ai/tinyagent/api/agent
- Monitor: https://docs.tinyfish.ai/tinymonitor/api-reference
- Authentication: https://docs.tinyfish.ai/authentication


## End-to-end Search to Fetch workflow

Run the included command to discover public opportunities and fetch the top source pages for review:

```bash
python live_scout.py "open student AI agent bounties" --limit 5 --domains tinyfish.ai,tinybounties.com
```

This makes one TinySearch request and up to five TinyFetch URL reads. It prints structured JSON containing the search results, fetched page content, and per-URL errors. It does not start a TinyAgent run, create a scheduled Monitor, claim a bounty, or submit anything. The `live_scout.py` and `test_live_scout.py` files are part of the repository.
