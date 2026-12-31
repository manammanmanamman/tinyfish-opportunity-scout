# Live TinyFish Agent integration

Opportunity Scout now includes an **optional** TinyFish TinyAgent API connector in `tinyfish_agent.py`. The original local scanner and dashboard remain intact and usable without a TinyFish API key.

## Set up the API key locally

1. Create or copy your API key from the TinyFish dashboard's API Keys page.
2. Set it as an environment variable named `TINYFISH_API_KEY`. Do not put it in source code, `sources.json`, screenshots, public issue comments, or GitHub commits.
3. Install dependencies: `python -m pip install -r requirements.txt`.
4. Run one live task from a terminal:

```bash
python tinyfish_agent.py "https://www.tinybounties.com/" "Inspect the public bounty board. Extract visible bounty names, status, deadlines, and submission requirements. Do not sign in, claim, or submit anything."
```

The connector calls TinyFish TinyAgent `POST https://agent.tinyfish.ai/v1/automation/run` with `X-API-Key` authentication and the documented `url` + `goal` JSON body. API usage may incur wallet charges. This connector does not automatically claim or submit bounties.

## Tests and honest status

Run `python -m unittest -v`. Connector tests mock HTTP and do not spend TinyFish credits. A passing local test proves request formation and error handling only. A live integration is verified only after an API-key-backed run returns a successful TinyFish result.

## Official docs

- TinyAgent endpoints: https://docs.tinyfish.ai/tinyagent/api/agent/endpoints
- API authentication: https://docs.tinyfish.ai/authentication
- Synchronous browser automation: https://docs.tinyfish.ai/api-reference/automation/run-browser-automation-synchronously
