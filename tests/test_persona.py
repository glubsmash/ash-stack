import runpy
import shutil
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "plugins/ash-stack/skills/persona-test"
api = runpy.run_path(str(ROOT / "scripts/persona.py"))


def example(name):
    return api["read"](ROOT / "examples" / (name + ".json"))


class PersonaTest(unittest.TestCase):
    def setUp(self):
        self.profile = example("profile")
        self.start = example("start")
        self.private = example("private")

    def brief(self):
        return api["brief"](self.profile, self.start, self.private)

    def test_public_only(self):
        message = self.brief()
        self.assertIn(self.start["task"], message)
        self.assertNotIn(self.private[0], message)

    def test_extra_fields(self):
        for record in (self.start, self.profile):
            record["objective"] = "hidden"
            with self.assertRaises(ValueError):
                self.brief()
            del record["objective"]

    def test_private_trait(self):
        self.profile["traits"].append("LOBBY  discovery\nstudy")
        with self.assertRaises(ValueError):
            self.brief()

    def test_missing_behaviour(self):
        self.profile["traits"] = []
        with self.assertRaises(ValueError):
            self.brief()

    def test_closed_session(self):
        log = example("session")
        log["steps"].insert(0, dict(log["steps"][0], status="quit"))
        with self.assertRaises(ValueError):
            api["validate"](log, "session")

    def test_comparable(self):
        left, right = example("session"), example("variant")
        result = api["compare"](left, right)
        self.assertIn("belief", result["differences"][0]["fields"])
        right["task"] = "Other"
        with self.assertRaises(ValueError):
            api["compare"](left, right)

    def test_image_name_hidden(self):
        with tempfile.TemporaryDirectory() as folder:
            image = Path(folder) / "confusing-variant.PNG"
            image.write_bytes(b"pixels")
            message = api["show"](image)
            staged = Path(message.split("now: ")[1])
            self.addCleanup(shutil.rmtree, staged.parent)
            self.assertNotIn("confusing", message)
            self.assertEqual([p.name for p in staged.parent.iterdir()], ["view.png"])
            self.assertEqual(staged.read_bytes(), b"pixels")
            with self.assertRaises(ValueError):
                api["show"](Path(folder) / "notes.md")

    def test_page_is_staged_to_use(self):
        with tempfile.TemporaryDirectory() as folder:
            page = Path(folder) / "confusing-variant.html"
            page.write_text("<button>Go</button>")
            message = api["show"](page)
            staged = Path(message.split("now: ")[1])
            self.addCleanup(shutil.rmtree, staged.parent)
            self.assertTrue(message.startswith("Use this page."))
            self.assertNotIn("confusing", message)
            self.assertEqual([p.name for p in staged.parent.iterdir()], ["view.html"])
            self.assertEqual(staged.read_bytes(), page.read_bytes())
