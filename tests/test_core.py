import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from border_crossing.core import FIELDS, analyze, demo, demo_text, grafico_svg
from border_crossing.server import route
import json

GOOD = {"passportMonths": 24, "documents": 6, "queueMin": 20, "bufferMin": 120, "insuranceDays": 30}
BAD = {"passportMonths": 0, "documents": 0, "queueMin": 600, "bufferMin": 0, "insuranceDays": 0}

class CoreTest(unittest.TestCase):
    def test_ideal_scores_high(self):
        r = analyze(GOOD); self.assertGreaterEqual(r["score"], 95); self.assertEqual(r["band"], "excellent")
    def test_poor_scores_low_with_recommendations(self):
        r = analyze(BAD); self.assertLess(r["score"], 50); self.assertGreaterEqual(len(r["recommendations"]), 3)
    def test_derived_finite(self):
        self.assertEqual(len(analyze(GOOD)["derived"]), 2)
    def test_validation(self):
        with self.assertRaises(ValueError): analyze({})
        over = dict(GOOD); over[FIELDS[0]["key"]] = FIELDS[0]["max"] + 1
        with self.assertRaises(ValueError): analyze(over)
    def test_demo_deterministic(self):
        d = demo(); self.assertEqual(len(d["items"]), 6); self.assertEqual(demo_text(), demo_text())
    def test_grafico(self):
        svg = grafico_svg(); self.assertIn("#f87171", svg); self.assertEqual(svg, grafico_svg())
    def test_routes(self):
        status, _, body = route("GET", "/api/health")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body), {"ok": True, "agente": "ara1870", "porta": 18700})
        status, _, body = route("POST", "/api/check", json.dumps(GOOD).encode())
        self.assertEqual(status, 200); self.assertIn("score", json.loads(body))
        self.assertEqual(route("POST", "/api/check", b"{}")[0], 400)
        self.assertEqual(route("GET", "/nope")[0], 404)

if __name__ == "__main__":
    unittest.main()
