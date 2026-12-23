"""Checks archive labeling and the frozen trend scorecard after a build."""
import csv, json, os, re, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read()

class FreshnessAndScorecard(unittest.TestCase):
    def test_homepage_is_archive_not_live(self):
        h = read("index.html")
        self.assertIn("Last verified 31 Oct 2026, 09:00 GMT", h)
        self.assertIn("Archive.", h)
        self.assertIn("not a live feed", h.lower())
        self.assertNotIn("Everything trending right now", h)
        self.assertNotIn("what's trending right now", h)
        self.assertNotIn("refreshed every day", h)
        self.assertIn('aria-label="Archive cards from 31 Oct 2026"', h)

    def test_news_hub_is_archive(self):
        h = read("news/index.html")
        self.assertIn("News archive", h)
        self.assertIn("Last verified 31 Oct 2026, 09:00 GMT", h)
        self.assertNotIn("what's trending now", h)

    def test_scorecard_has_hits_misses_unmatched_and_csv(self):
        h = read("trend-scorecard/index.html")
        self.assertIn("Wikipedia pageview history", h)
        self.assertIn("not US search volume", h)
        self.assertIn("Hits", h)
        self.assertIn("Misses", h)
        self.assertIn("Unmatched", h)
        self.assertIn("trend-scorecard.csv", h)
        with open(os.path.join(ROOT, "trend-scorecard/scorecard.json"), encoding="utf-8") as fh:
            data = json.load(fh)
        self.assertEqual(data["summary"]["cards"], 131)
        self.assertGreater(data["summary"]["hits"], 0)
        self.assertGreater(data["summary"]["misses"], 0)
        self.assertGreater(data["summary"]["unmatched"], 0)
        self.assertEqual(data["summary"]["hits"] + data["summary"]["misses"] + data["summary"]["unmatched"], 131)
        with open(os.path.join(ROOT, "trend-scorecard/trend-scorecard.csv"), encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 131)
        self.assertTrue(any(r["result"] == "hit" for r in rows))
        self.assertTrue(any(r["result"] == "miss" for r in rows))
        self.assertTrue(any(r["result"] == "unmatched" for r in rows))

    def test_no_visible_ai_generated_image_labels(self):
        bad = []
        for dirpath, _, files in os.walk(ROOT):
            if "/.git" in dirpath or dirpath.endswith(".git"):
                continue
            for name in files:
                if not name.endswith(".html"):
                    continue
                path = os.path.join(dirpath, name)
                with open(path, encoding="utf-8") as fh:
                    text = fh.read()
                if re.search(r">AI-generated image<", text):
                    bad.append(os.path.relpath(path, ROOT))
        self.assertEqual(bad, [])

    def test_standing_files_untouched_in_purpose(self):
        robots = read("robots.txt")
        self.assertIn("Sitemap: https://trendsincoming.com/sitemap.xml", robots)
        self.assertEqual(read("CNAME").strip(), "trendsincoming.com")
        home = read("index.html")
        self.assertIn("G-QEDBM8NSRP", home)
        self.assertIn("mtm-analytics-consent", home)
        self.assertIn("cloudflareinsights.com/beacon.min.js", home)
        self.assertNotIn("adsbygoogle.js?client=ca-pub-NEW", home)

if __name__ == "__main__":
    unittest.main()
