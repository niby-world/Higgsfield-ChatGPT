import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import build_prompts
import credits

PROJECTS = {
    path.parent: json.loads(path.read_text(encoding="utf-8"))
    for path in sorted((ROOT / "examples").glob("*/project.json"))
}
PROJECT = PROJECTS[ROOT / "examples" / "lantern_courier"]


class Credits(unittest.TestCase):
    def test_published_prices(self):
        self.assertEqual(credits.video(10, "480p"), 10)
        self.assertEqual(credits.video(45, "1080p"), 112.5)
        self.assertEqual(credits.video(10, "1080p", 4), 100)

    def test_length_limits(self):
        for seconds in (2, 46):
            with self.assertRaises(ValueError):
                credits.video(seconds, "480p")


class Prompts(unittest.TestCase):
    def test_examples_are_valid(self):
        for folder, project in PROJECTS.items():
            self.assertEqual(build_prompts.check(project), [], folder.name)

    def test_gap_is_found(self):
        broken = copy.deepcopy(PROJECT)
        broken["scenes"][0]["shots"][1][0] += 1
        self.assertTrue(build_prompts.check(broken))

    def test_saved_prompts_are_current(self):
        for folder, project in PROJECTS.items():
            for scene in project["scenes"]:
                saved = (folder / "scenes" / f"scene_{scene['id']}.md").read_text(encoding="utf-8")
                self.assertEqual(saved, build_prompts.build(project, scene))


if __name__ == "__main__":
    unittest.main()
