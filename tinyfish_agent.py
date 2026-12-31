"""Optional live TinyFish TinyAgent connector for Opportunity Scout.

Requires a user-owned API key in TINYFISH_API_KEY. Never stores or prints the key.
"""
from __future__ import annotations
import os
from urllib.parse import urlparse
import requests

API_URL = "https://agent.tinyfish.ai/v1/automation/run"
TIMEOUT = 180

class TinyFishConfigError(RuntimeError):
    pass

def run_agent(url: str, goal: str, *, api_key: str | None = None, session=None) -> dict:
    """Run one goal-based browser task and return TinyFish' JSON response."""
    parsed = urlparse((url or "").strip())
    if parsed.scheme != "https" or not parsed.netloc:
        raise ValueError("Target URL must be a complete HTTPS URL.")
    goal = (goal or "").strip()
    if not goal:
        raise ValueError("A task goal is required.")
    key = api_key or os.environ.get("TINYFISH_API_KEY", "")
    if not key.strip():
        raise TinyFishConfigError(
            "TINYFISH_API_KEY is missing. Set it in your local environment; never paste it into the dashboard or commit it."
        )
    client = session or requests
    response = client.post(
        API_URL,
        headers={"X-API-Key": key, "Content-Type": "application/json"},
        json={"url": url.strip(), "goal": goal},
        timeout=TIMEOUT,
    )
    response.raise_for_status()
    try:
        data = response.json()
    except ValueError as exc:
        raise RuntimeError("TinyFish returned a non-JSON response.") from exc
    if not isinstance(data, dict):
        raise RuntimeError("TinyFish response must be a JSON object.")
    return data

if __name__ == "__main__":
    import argparse, json
    parser = argparse.ArgumentParser(description="Run one live TinyFish browser-agent task.")
    parser.add_argument("url", help="HTTPS target page")
    parser.add_argument("goal", help="Natural-language browser task")
    args = parser.parse_args()
    print(json.dumps(run_agent(args.url, args.goal), ensure_ascii=False, indent=2))
