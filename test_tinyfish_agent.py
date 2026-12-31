import unittest
from unittest.mock import Mock
from tinyfish_agent import run_agent, TinyFishConfigError

class TinyFishAgentTests(unittest.TestCase):
    def test_requires_https(self):
        with self.assertRaises(ValueError):
            run_agent("http://example.com", "Read page", api_key="test")

    def test_requires_goal(self):
        with self.assertRaises(ValueError):
            run_agent("https://example.com", " ", api_key="test")

    def test_missing_key_is_safe_error(self):
        with unittest.mock.patch.dict("os.environ", {"TINYFISH_API_KEY": ""}):
            with self.assertRaises(TinyFishConfigError):
                run_agent("https://example.com", "Read page", api_key="")

    def test_posts_expected_payload_and_returns_json(self):
        session = Mock()
        response = Mock()
        response.json.return_value = {"status": "COMPLETED", "result": "ok"}
        session.post.return_value = response
        out = run_agent("https://example.com", "Find the title", api_key="secret-test-key", session=session)
        session.post.assert_called_once()
        args, kwargs = session.post.call_args
        self.assertEqual(args[0], "https://agent.tinyfish.ai/v1/automation/run")
        self.assertEqual(kwargs["headers"]["X-API-Key"], "secret-test-key")
        self.assertEqual(kwargs["json"], {"url": "https://example.com", "goal": "Find the title"})
        self.assertEqual(out, {"status": "COMPLETED", "result": "ok"})
        response.raise_for_status.assert_called_once()

if __name__ == "__main__":
    unittest.main()
