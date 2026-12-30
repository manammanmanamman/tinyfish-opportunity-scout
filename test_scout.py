import hashlib, unittest
from unittest.mock import Mock
import requests
from scout import clean_html, valid_url, scan_one, score

class Tests(unittest.TestCase):
    def test_html_cleanup(self):
        t=clean_html("<html><head><title>hidden</title></head><body><p>Open bounty</p><script>noise()</script></body></html>")
        self.assertIn("Open bounty",t); self.assertNotIn("noise()",t); self.assertNotIn("<p>",t)
    def test_url_validation(self):
        self.assertTrue(valid_url("https://example.com/a")); self.assertFalse(valid_url("file:///tmp/x")); self.assertFalse(valid_url("invalid"))
    def test_first_check_and_signals(self):
        s=Mock(); r=Mock(); r.text="<h1>Student bounty challenge</h1><p>Apply before deadline.</p>"; s.get.return_value=r
        out=scan_one({"name":"Demo","url":"https://example.com"},{},s)
        self.assertEqual(out["status"],"FIRST CHECK"); self.assertTrue({"bounty","deadline"}.issubset(set(out["signals"])))
    def test_unchanged(self):
        s=Mock(); r=Mock(); r.text="<p>Open challenge</p>"; s.get.return_value=r
        digest=hashlib.sha256(clean_html(r.text).encode()).hexdigest()
        out=scan_one({"name":"Demo","url":"https://example.com"},{"https://example.com":{"hash":digest}},s)
        self.assertEqual(out["status"],"UNCHANGED")
    def test_bad_url_never_fetches(self):
        s=Mock(); out=scan_one({"name":"Bad","url":"javascript:alert(1)"},{},s)
        self.assertEqual(out["status"],"SKIPPED"); s.get.assert_not_called()
    def test_timeout_is_reported(self):
        s=Mock(); s.get.side_effect=requests.Timeout("timeout")
        out=scan_one({"name":"Demo","url":"https://example.com"},{},s)
        self.assertEqual(out["status"],"ERROR"); self.assertIn("Timeout",out["error"])
    def test_score_is_bounded(self):
        self.assertGreaterEqual(score("abc",["bounty"]),0); self.assertLessEqual(score("abc",["bounty"]),100)
if __name__=="__main__": unittest.main()
