"""Unit tests for hummbl-wargame static edge package."""

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC_DIR = ROOT / "public"


class TestHummblWargameSite(unittest.TestCase):

    def test_public_index_html_exists(self):
        index_file = PUBLIC_DIR / "index.html"
        self.assertTrue(index_file.exists(), "public/index.html must exist")
        content = index_file.read_text(encoding="utf-8")
        self.assertGreater(len(content), 1000)
        self.assertIn("HUMMBL Wargame Studio", content)
        self.assertIn("Tabletop Exercise", content)

    def test_zero_external_dependencies(self):
        index_file = PUBLIC_DIR / "index.html"
        content = index_file.read_text(encoding="utf-8")

        # No external script tags
        scripts = re.findall(r'<script[^>]+src=["\'](http[s]?:)?//', content, re.IGNORECASE)
        self.assertEqual(len(scripts), 0, f"Found external script tags: {scripts}")

        # No external stylesheet links
        links = re.findall(r'<link[^>]+rel=["\']stylesheet["\'][^>]+href=["\'](http[s]?:)?//', content, re.IGNORECASE)
        self.assertEqual(len(links), 0, f"Found external stylesheets: {links}")

    def test_threat_categories_api(self):
        tc_path = PUBLIC_DIR / "api" / "threat_categories.json"
        self.assertTrue(tc_path.exists())
        data = json.loads(tc_path.read_text(encoding="utf-8"))
        self.assertIsInstance(data, list)
        self.assertEqual(len(data), 7)
        ids = [c["id"] for c in data]
        self.assertEqual(ids, ["A", "B", "C", "D", "E", "F", "G"])

    def test_defense_layers_api(self):
        dl_path = PUBLIC_DIR / "api" / "defense_layers.json"
        self.assertTrue(dl_path.exists())
        data = json.loads(dl_path.read_text(encoding="utf-8"))
        self.assertIsInstance(data, list)
        self.assertEqual(len(data), 5)
        layers = [l["layer"] for l in data]
        self.assertIn("Preventive", layers)
        self.assertIn("Detective", layers)
        self.assertIn("Corrective", layers)
        self.assertIn("Compensating", layers)

    def test_sample_scenarios_api(self):
        sc_path = PUBLIC_DIR / "api" / "sample_scenarios.json"
        self.assertTrue(sc_path.exists())
        data = json.loads(sc_path.read_text(encoding="utf-8"))
        self.assertIsInstance(data, list)
        self.assertGreaterEqual(len(data), 2)
        scenario = data[0]
        self.assertIn("target", scenario)
        self.assertIn("red_findings", scenario)
        self.assertIn("blue_controls", scenario)
        self.assertIn("purple_reconciliation", scenario)

    def test_wargame_schema_api(self):
        schema_path = PUBLIC_DIR / "api" / "wargame_schema.json"
        self.assertTrue(schema_path.exists())
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        self.assertEqual(schema["title"], "HummblWargameExerciseReport")
        self.assertIn("exercise_id", schema["required"])

    def test_wrangler_config(self):
        wrangler_file = ROOT / "wrangler.toml"
        self.assertTrue(wrangler_file.exists())
        content = wrangler_file.read_text(encoding="utf-8")
        self.assertIn('name = "hummbl-wargame"', content)
        self.assertIn('pages_build_output_dir = "public"', content)


if __name__ == "__main__":
    unittest.main()
