import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from border_crossing.web import I18N, PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")

class I18nTest(unittest.TestCase):
    def test_three_dicts_same_keys(self):
        self.assertEqual(sorted(I18N["pt"]), sorted(I18N["en"]))
        self.assertEqual(sorted(I18N["es"]), sorted(I18N["en"]))
        self.assertGreaterEqual(len(I18N["en"]), 25)
    def test_page_selector_localstorage_en_default(self):
        for s in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "localStorage", 'var lang="en"'):
            self.assertIn(s, PAGE)
    def test_readmes_cross_link(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            self.assertTrue(os.path.exists(os.path.join(ROOT, f)), f)
        with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as fh:
            md = fh.read()
        self.assertIn("README.pt-BR.md", md); self.assertIn("README.es.md", md)
        self.assertIn("assets/demo.gif", md); self.assertIn("assets/grafico.svg", md)

if __name__ == "__main__":
    unittest.main()
