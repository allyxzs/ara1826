import copy, json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from trailhead_planner.core import DEMO, analyze, chart_svg
from trailhead_planner.web import PAGE
ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestCore(unittest.TestCase):
    def test_demo_verdict(self):
        r = analyze(copy.deepcopy(DEMO))
        self.assertEqual(r["agent"], "ara1826")
        self.assertIn(r["verdict"], ["ready","caution","blocked","feasible","none_feasible"])
        self.assertTrue(r["rows"] and r["metrics"])
    def test_demo_expected(self):
        r = analyze(copy.deepcopy(DEMO))
        m = {x["key"]: x["value"] for x in r["metrics"]}
        self.assertEqual(m["feasible"], 3)
        self.assertEqual(r["rows"][0]["name"], "Carro Alugado")
        self.assertEqual(r["rows"][0]["status"], "best")
        tight = copy.deepcopy(DEMO); tight["hike_hours"] = 14
        self.assertEqual(analyze(tight)["verdict"], "none_feasible")
    def test_errors(self):
        with self.assertRaises(ValueError): analyze({})
        with self.assertRaises(ValueError): analyze([])
        bad = copy.deepcopy(DEMO)
        for k in list(bad):
            if isinstance(bad[k], (int, float)): bad[k] = -999
        with self.assertRaises(ValueError): analyze(bad)
    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg())
        self.assertIn("ara1826".upper().replace("ARA", "ARA "), chart_svg())
    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/acessos.json"), encoding="utf-8") as f:
            self.assertTrue(analyze(json.load(f))["rows"])
    def test_trilingual_page(self):
        for needle in ['"en":', '"pt":', '"es":', "localStorage", "ara1826-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"']:
            self.assertIn(needle, PAGE)
        for key in ["title", "subtitle", "analyze", "demo", "results", "limits"]:
            self.assertEqual(len(re.findall(r'"' + key + r'":', PAGE)), 3, key)
    def test_i18n_same_keys(self):
        m = re.search(r"const I18N=(\{.*?\});const DEMO", PAGE, re.S)
        i18n = json.loads(m.group(1))
        self.assertEqual(set(i18n["en"]), set(i18n["pt"]))
        self.assertEqual(set(i18n["en"]), set(i18n["es"]))
    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh: txt = fh.read()
            for link in ["README.pt-BR.md", "README.es.md", "assets/demo.gif", "assets/print.png"]:
                self.assertIn(link, txt, f)

if __name__ == "__main__":
    unittest.main()
