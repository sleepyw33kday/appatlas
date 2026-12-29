"""End-to-end checks for the standalone builder, using only synthetic data."""
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest


HERE = Path(__file__).resolve().parent
BUILDER = HERE.parent / "references" / "build_atlas.py"


class BuildAtlasTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        script = self.root / "references" / BUILDER.name
        script.parent.mkdir()
        shutil.copyfile(BUILDER, script)
        self.script = script
        self.output = self.root / "_artifact" / "atlas.html"

    def build(self):
        result = subprocess.run([sys.executable, self.script], cwd=self.root,
                                check=True, capture_output=True, text=True)
        return result.stdout + result.stderr

    def payload(self, key):
        start = self.script_text.index(key + "=") + len(key) + 1
        return json.JSONDecoder().raw_decode(self.script_text[start:])[0]

    def test_sample(self):
        shutil.copytree(HERE / "sample", self.root, dirs_exist_ok=True)
        log = self.build()
        self.assertTrue(self.output.is_file())
        self.assertIn("3 screens, 2 links", log)
        self.assertIn("dangling link -> 24-signal-log/missing", log)
        page = self.output.read_text(encoding="utf-8")
        self.assertNotRegex(page, r"""(?i)<(?:script|link|img)\b[^>]*\b(?:src|href)\s*=\s*["']?(?:https?:)?//""")
        self.assertEqual(page.count("</script>"), 1)
        self.assertIn(r"<\/script>", page)
        self.script_text = page.split("<script>", 1)[1].split("</script>", 1)[0]
        screens = self.payload("SCREENS")
        self.assertEqual(len(screens), 3)
        targets = [link["to"] for screen in screens for link in screen["links"]]
        self.assertEqual(targets, ["01-orbit-map/legend", "24-signal-log/pulses"])
        self.assertEqual(self.payload("TITLES"), {"01-orbit-map": "Orbital Map",
                                                 "24-signal-log": "Signal Log"})
        self.assertEqual(screens[-1]["sectionTitle"], "Signal Log")
        self.assertIn("Orbit overview", self.payload("SPECS")["01-orbit-map"])
        self.assertNotIn("SECTION_TITLES", BUILDER.read_text(encoding="utf-8"))
        images = self.payload("IMG")
        self.assertEqual(set(images), {s["id"] for s in screens})
        for uri in images.values():
            self.assertTrue(uri.startswith("data:image/png;base64,"))
        facets = self.payload("FACETS")
        for key, value in (("Viewport", "1440"), ("Theme", "light"), ("Coverage", "seen")):
            self.assertEqual(facets[key], [[value, 1]])
        self.assertEqual(self.payload("EXTRA_TABS"),
                         json.loads((self.root / "extra_tabs.json").read_text()))
        if shutil.which("node"):
            subprocess.run(["node", "--check", "-"], input=self.script_text, text=True, check=True)

    def test_without_optional_files_or_fields(self):
        shutil.copytree(HERE / "sample", self.root, dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns("sections.json", "extra_tabs.json", "01-orbit-map"))
        (self.root / "unrelated").mkdir()
        (self.root / "03-file").touch()
        self.build()
        self.script_text = self.output.read_text().split("<script>", 1)[1]
        self.assertEqual(self.payload("EXTRA_TABS"), [])
        self.assertEqual(self.payload("TITLES"), {"24-signal-log": "Signal Log"})
        self.assertEqual(set(self.payload("FACETS")), {"Page types", "Flows", "Patterns", "States"})

    def test_fresh_root(self):
        self.assertIn("No screens.json records found", self.build())
        self.assertTrue(self.output.parent.is_dir())


if __name__ == "__main__":
    unittest.main()
