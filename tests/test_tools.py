import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import build_prompts
import credits

EXAMPLE = ROOT / "examples" / "lantern_courier"
PROJECT = json.loads((EXAMPLE / "project.json").read_text(encoding="utf-8"))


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
    def test_example_is_valid(self):
        self.assertEqual(build_prompts.check(PROJECT), [])

    def test_gap_is_found(self):
        broken = copy.deepcopy(PROJECT)
        broken["scenes"][0]["shots"][1][0] += 1
        self.assertTrue(build_prompts.check(broken))

    def test_saved_prompts_are_current(self):
        for scene in PROJECT["scenes"]:
            saved = (EXAMPLE / "scenes" / f"scene_{scene['id']}.md").read_text(encoding="utf-8")
            self.assertEqual(saved, build_prompts.build(PROJECT, scene))


if __name__ == "__main__":
    unittest.main()
