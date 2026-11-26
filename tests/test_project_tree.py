import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "plugins/ash-stack-project-tree/tools"))
from tree import MAP_PATH, Conflict, branch, change, import_map, initialize, new_map, read, validate


class ProjectTreeTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / MAP_PATH
        self.revision = initialize(self.path, new_map("Test project", ""))

    def test_approved_edit_preserves_parent_and_placement_and_rejects_stale_write(self):
        _, revision, child = change(self.path, self.revision, "add", {
            "id": "project", "fields": {"title": "Explore", "type": "Question"},
            "position": {"x": -350, "y": 60},
        })
        fields = {
            "type": "Decision", "status": "Done",
            "links": [{"kind": "source", "target": "docs/evidence.md"}],
        }
        _, saved_revision, _ = change(self.path, revision, "edit", {"id": child, "fields": fields})
        with self.assertRaises(Conflict):
            change(self.path, revision, "move", {"id": child, "position": {"x": 0, "y": 0}})
        saved, current_revision = read(self.path)
        self.assertEqual(current_revision, saved_revision)
        root, node = branch(saved, child)
        self.assertEqual(node["parent"], root["id"])
        self.assertEqual(node["position"], {"x": -350, "y": 60})
        self.assertEqual({key: node[key] for key in fields}, fields)
        self.assertIn("Open → Done", saved["history"][0]["message"])

    def test_reject_disconnected_cycle_and_preserve_existing_map_on_init(self):
        existing = self.path.read_bytes()
        candidate = new_map("Replacement", "")
        for node_id, parent in (("one", "two"), ("two", "one")):
            candidate["nodes"].append({
                "id": node_id, "parent": parent, "title": node_id, "type": "Idea",
                "status": "Open", "summary": "", "detail": "", "links": [],
            })
        with self.assertRaisesRegex(ValueError, "without cycles"):
            validate(candidate)
        with self.assertRaisesRegex(ValueError, "already exists"):
            initialize(self.path, new_map("Replacement", ""))
        self.assertEqual(self.path.read_bytes(), existing)

    def test_import_keeps_prototype_data_and_tidy_is_reversible(self):
        original = new_map("Prototype title", "")
        del original["version"]
        original["project"] = "Prototype title"
        original["nodes"][0]["links"] = ["https://example.com/source"]
        position = {"x": 24, "y": -15.5}
        original["nodes"][0]["position"] = position
        original["history"] = [{"at": "2026-11-26T02:00:00Z", "node": "project", "message": "Prototype"}]
        imported_path = self.path.with_name("imported.json")
        revision = initialize(imported_path, import_map(original))
        _, revision, _ = change(imported_path, revision, "tidy", {
            "positions": {"project": {"x": 0, "y": 0}}, "before": {"project": position},
        })
        change(imported_path, revision, "undo-tidy", {})
        result, _ = read(imported_path)
        root = result["nodes"][0]
        self.assertEqual(root["title"], "Prototype title")
        self.assertEqual(root["position"], position)
        self.assertEqual(root["links"], [{"kind": "source", "target": "https://example.com/source"}])
        self.assertEqual(result["history"][0]["message"], "Prototype")
        self.assertNotIn("layoutUndo", result)
