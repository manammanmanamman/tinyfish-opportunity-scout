"""Small, optional REST client for TinyFish Search, Fetch, and Monitor.

All calls require a user-owned TINYFISH_API_KEY. Search/Fetch have Hobby free
allowances; Monitor creation and runs may be billable. No calls happen on import.
"""
from __future__ import annotations
import os
from urllib.parse import urlparse
import requests

SEARCH_URL = "https://api.search.tinyfish.ai"
FETCH_URL = "https://api.fetch.tinyfish.ai"
MONITORS_URL = "https://agent.tinyfish.ai/v1/monitors"
TIMEOUT = 150

class TinyFishConfigError(RuntimeError):
    pass

def _key(api_key: str | None) -> str:
    key = api_key or os.environ.get("TINYFISH_API_KEY", "")
    if not key.strip():
        raise TinyFishConfigError("TINYFISH_API_KEY is missing; set it locally and never commit it.")
    return key.strip()

def _client(session=None):
    return session if session is not None else requests

def _json(response) -> dict:
    response.raise_for_status()
    try:
        data = response.json()
    except ValueError as exc:
        raise RuntimeError("TinyFish returned a non-JSON response.") from exc
    if not isinstance(data, dict):
        raise RuntimeError("TinyFish response must be a JSON object.")
    return data

def search_web(query: str, *, api_key: str | None = None, purpose: str | None = None,
               location: str | None = None, language: str | None = None,
               include_domains: str | None = None, recency_minutes: int | None = None,
               session=None) -> dict:
    query = (query or "").strip()
    if not query or len(query) > 2000:
        raise ValueError("Search query must contain 1–2000 characters.")
    params = {"query": query}
    for name, value in (("purpose", purpose), ("location", location),
                        ("language", language), ("include_domains", include_domains),
                        ("recency_minutes", recency_minutes)):
        if value is not None:
            params[name] = value
    if recency_minutes is not None and not 1 <= recency_minutes <= 5_256_000:
        raise ValueError("recency_minutes must be between 1 and 5,256,000.")
    response = _client(session).get(
        SEARCH_URL, headers={"X-API-Key": _key(api_key)}, params=params, timeout=TIMEOUT
    )
    return _json(response)

def fetch_pages(urls: list[str], *, api_key: str | None = None,
                purpose: str | None = None, format: str = "markdown",
                ttl: int | None = None, session=None) -> dict:
    if not isinstance(urls, list) or not 1 <= len(urls) <= 10:
        raise ValueError("Provide between 1 and 10 URLs.")
    for url in urls:
        parsed = urlparse(str(url))
        if parsed.scheme not in ("http", "https") or not parsed.netloc or parsed.username or parsed.password:
            raise ValueError("Each target must be a complete HTTP(S) URL without embedded credentials.")
    if format not in ("markdown", "html", "json"):
        raise ValueError("format must be markdown, html, or json.")
    payload = {"urls": urls, "format": format}
    if purpose is not None:
        payload["purpose"] = purpose
    if ttl is not None:
        if ttl < 0:
            raise ValueError("ttl cannot be negative.")
        payload["ttl"] = ttl
    response = _client(session).post(
        FETCH_URL,
        headers={"X-API-Key": _key(api_key), "Content-Type": "application/json"},
        json=payload, timeout=TIMEOUT,
    )
    return _json(response)

def list_monitors(*, api_key: str | None = None, session=None) -> dict:
    response = _client(session).get(
        MONITORS_URL, headers={"X-API-Key": _key(api_key)}, timeout=TIMEOUT
    )
    return _json(response)

def create_monitor(monitor_type: str, config: dict, schedule_cron: str, *,
                   name: str | None = None, purpose: str | None = None,
                   webhook_url: str | None = None, api_key: str | None = None,
                   session=None) -> dict:
    """Create a scheduled Monitor. This starts a paid/recurring service; call only after user approval."""
    if monitor_type not in ("fetch", "search"):
        raise ValueError("monitor_type must be fetch or search.")
    if not isinstance(config, dict) or not config:
        raise ValueError("Monitor config must be a non-empty object.")
    cron_parts = (schedule_cron or "").strip().split()
    if cron_parts and cron_parts[0].startswith("CRON_TZ="):
        valid_cron = len(cron_parts) == 6 and bool(cron_parts[0][8:])
    else:
        valid_cron = len(cron_parts) == 5
    if not valid_cron:
        raise ValueError("schedule_cron must contain five cron fields, optionally after a CRON_TZ=IANA/Zone prefix.")
    payload = {"type": monitor_type, "config": config, "schedule_cron": schedule_cron}
    for key, value in (("name", name), ("purpose", purpose), ("webhook_url", webhook_url)):
        if value is not None:
            payload[key] = value
    response = _client(session).post(
        MONITORS_URL,
        headers={"X-API-Key": _key(api_key), "Content-Type": "application/json"},
        json=payload, timeout=TIMEOUT,
    )
    return _json(response)

def run_monitor(monitor_id: str, *, api_key: str | None = None, session=None) -> dict:
    if not monitor_id.strip():
        raise ValueError("monitor_id is required.")
    response = _client(session).post(
        f"{MONITORS_URL}/{monitor_id}/runs",
        headers={"X-API-Key": _key(api_key)}, timeout=TIMEOUT,
    )
    return _json(response)

def set_monitor_status(monitor_id: str, status: str, *,
                       api_key: str | None = None, session=None) -> dict:
    if not monitor_id.strip() or status not in ("active", "paused"):
        raise ValueError("A monitor ID and status active/paused are required.")
    response = _client(session).patch(
        f"{MONITORS_URL}/{monitor_id}",
        headers={"X-API-Key": _key(api_key), "Content-Type": "application/json"},
        json={"status": status}, timeout=TIMEOUT,
    )
    return _json(response)
