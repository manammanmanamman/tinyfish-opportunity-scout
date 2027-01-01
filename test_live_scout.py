import unittest
from live_scout import discover_and_read

class LiveScoutTests(unittest.TestCase):
    def test_search_results_are_fetched_in_order(self):
        calls = {}
        def fake_search(query, **kwargs):
            calls["query"] = query
            return {"results": [
                {"title": "A", "url": "https://a.example"},
                {"title": "B", "url": "https://b.example"},
                {"title": "No URL"},
            ]}
        def fake_fetch(urls, **kwargs):
            calls["urls"] = urls
            calls["format"] = kwargs["format"]
            return {"results": [{"url": urls[0], "text": "Brief A"}], "errors": []}
        result = discover_and_read("open grants", limit=2, search_fn=fake_search, fetch_fn=fake_fetch)
        self.assertEqual(calls["query"], "open grants")
        self.assertEqual(calls["urls"], ["https://a.example", "https://b.example"])
        self.assertEqual(calls["format"], "markdown")
        self.assertEqual(result["pages"]["results"][0]["text"], "Brief A")

    def test_empty_search_does_not_fetch(self):
        def fake_search(query, **kwargs):
            return {"results": []}
        def should_not_fetch(*args, **kwargs):
            self.fail("Fetch should not run when Search returns no URLs")
        result = discover_and_read("nothing", search_fn=fake_search, fetch_fn=should_not_fetch)
        self.assertEqual(result["pages"], {"results": [], "errors": []})

    def test_limit_must_be_between_one_and_ten(self):
        with self.assertRaises(ValueError):
            discover_and_read("query", limit=11)

if __name__ == "__main__":
    unittest.main()
