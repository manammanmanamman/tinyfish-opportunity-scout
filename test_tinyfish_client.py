import unittest
from unittest.mock import Mock
from tinyfish_client import (
    search_web, fetch_pages, list_monitors, create_monitor,
    run_monitor, set_monitor_status, TinyFishConfigError,
)

def mocked_session(method_name, response):
    session = Mock()
    getattr(session, method_name).return_value = response
    return session

class TinyFishClientTests(unittest.TestCase):
    def response(self, payload):
        response = Mock()
        response.json.return_value = payload
        return response

    def test_search_uses_documented_endpoint_and_params(self):
        session = mocked_session("get", self.response({"results": [], "total_results": 0}))
        result = search_web("student grants", api_key="test", purpose="Find live opportunities",
                            include_domains="example.org", session=session)
        args, kwargs = session.get.call_args
        self.assertEqual(args[0], "https://api.search.tinyfish.ai")
        self.assertEqual(kwargs["params"]["query"], "student grants")
        self.assertEqual(kwargs["params"]["include_domains"], "example.org")
        self.assertEqual(result["total_results"], 0)
        response = session.get.return_value
        response.raise_for_status.assert_called_once()

    def test_fetch_uses_documented_payload(self):
        session = mocked_session("post", self.response({"results": [{"text": "ok"}], "errors": []}))
        result = fetch_pages(["https://example.org"], api_key="test", ttl=0, session=session)
        args, kwargs = session.post.call_args
        self.assertEqual(args[0], "https://api.fetch.tinyfish.ai")
        self.assertEqual(kwargs["json"], {"urls": ["https://example.org"], "format": "markdown", "ttl": 0})
        self.assertEqual(result["results"][0]["text"], "ok")

    def test_fetch_rejects_embedded_credentials(self):
        with self.assertRaises(ValueError):
            fetch_pages(["https://user:pass@example.org"], api_key="test")

    def test_search_validates_query(self):
        with self.assertRaises(ValueError):
            search_web(" ", api_key="test")

    def test_missing_key(self):
        with self.assertRaises(TinyFishConfigError):
            list_monitors(api_key="")

    def test_create_monitor_sends_schedule_and_config(self):
        session = mocked_session("post", self.response({"monitor": {"id": "m1"}, "run": {}}))
        result = create_monitor("search", {"query": "new bounties", "result_limit": 5},
                                "0 9 * * 1", name="Bounty watch", api_key="test", session=session)
        kwargs = session.post.call_args.kwargs
        self.assertEqual(kwargs["json"]["type"], "search")
        self.assertEqual(kwargs["json"]["schedule_cron"], "0 9 * * 1")
        self.assertEqual(result["monitor"]["id"], "m1")

    def test_create_monitor_rejects_bad_cron(self):
        with self.assertRaises(ValueError):
            create_monitor("search", {"query": "bounties"}, "CRON_TZ= 0 9 * *")

    def test_run_monitor(self):
        session = mocked_session("post", self.response({"run": {"outcome": "baseline"}}))
        run_monitor("m1", api_key="test", session=session)
        self.assertTrue(session.post.call_args.args[0].endswith("/m1/runs"))

    def test_pause_resume_endpoint(self):
        session = mocked_session("patch", self.response({"status": "paused"}))
        set_monitor_status("m1", "paused", api_key="test", session=session)
        self.assertEqual(session.patch.call_args.kwargs["json"], {"status": "paused"})

if __name__ == "__main__":
    unittest.main()
