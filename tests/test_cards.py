"""The card renderers and the aggregation they draw from, without a network."""

import unittest

import fetch_analytics
import generate_cards


class CardSvgTests(unittest.TestCase):
    def test_text_is_escaped_before_it_reaches_the_svg(self):
        svg = generate_cards.card_svg(180, 70, "A & B", "<script>x</script>", "sub")
        self.assertIn("A &amp; B", svg)
        self.assertIn("&lt;script&gt;x&lt;/script&gt;", svg)
        self.assertNotIn("<script>", svg)

    def test_card_carries_its_title_and_value(self):
        svg = generate_cards.card_svg(180, 70, "Total Views", "1818", "1000 views/hour")
        self.assertIn(">Total Views<", svg)
        self.assertIn(">1818<", svg)
        self.assertIn(">1000 views/hour<", svg)
        self.assertTrue(svg.startswith("<svg"))


class BarSvgTests(unittest.TestCase):
    def test_empty_series_says_so_instead_of_drawing_nothing(self):
        svg = generate_cards.bar_svg(540, 120, {}, "24-Hour Activity")
        self.assertIn("No data yet", svg)

    def test_the_tallest_bucket_gets_the_tallest_bar(self):
        svg = generate_cards.bar_svg(540, 120, {"09:00": 1, "10:00": 10}, "24-Hour Activity")
        bars = [part for part in svg.split("<rect") if 'rx="2"' in part]
        heights = [int(part.split('height="')[1].split('"')[0]) for part in bars]
        self.assertEqual(max(heights), 80)  # height - 40 for the maximum value
        self.assertLess(min(heights), max(heights))

    def test_list_rows_are_escaped(self):
        svg = generate_cards.list_svg(260, 100, [("<b>mobile</b>", "3")], "Devices")
        self.assertIn("&lt;b&gt;mobile&lt;/b&gt;", svg)


class AggregationTests(unittest.TestCase):
    def test_referrers_devices_countries_and_hours_are_counted(self):
        payload = {
            "count": 4,
            "detailed": [
                {"referrer": "https://www.google.com/", "device": "mobile", "country": "DE", "time": "2026-12-08T10:05:00Z"},
                {"referrer": "https://t.co/abc", "device": "desktop", "country": "US", "time": "2026-12-08T10:45:00Z"},
                {"referrer": "https://github.com/Retsumdk", "device": "desktop", "country": "US", "time": "2026-12-08T11:02:00Z"},
                {"device": "tablet", "country": "DE", "time": "not a timestamp"},
            ],
        }
        cards = fetch_analytics.generate_cards(payload)
        self.assertEqual(cards["count"], 4)
        self.assertEqual(cards["hourly"], 3)  # the unparseable timestamp is skipped, not fatal
        sources = dict(cards["sources"])
        self.assertEqual(sources["Google"], 1)
        self.assertEqual(sources["Twitter/X"], 1)
        self.assertEqual(sources["GitHub"], 1)
        self.assertEqual(sources["Direct"], 1)
        self.assertEqual(dict(cards["countries"]), {"DE": 2, "US": 2})
        self.assertEqual(dict(cards["devices"])["desktop"], 2)
        self.assertEqual(cards["hours"], {"10:00": 2, "11:00": 1})


if __name__ == "__main__":
    unittest.main()
