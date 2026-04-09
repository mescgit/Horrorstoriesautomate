import unittest
import os
import glob
import re

class TestStoryGen(unittest.TestCase):
    def test_story_format(self):
        story_files = glob.glob("content/horror/*.md")
        if not story_files:
            self.skipTest("No stories generated yet to test format.")

        for filepath in story_files:
            with open(filepath, "r") as f:
                content = f.read()

            # Verify basic structure
            self.assertIn("# Title:", content, f"Missing Title in {filepath}")
            self.assertIn("## Summary", content, f"Missing Summary in {filepath}")
            self.assertIn("## Story", content, f"Missing Story in {filepath}")
            self.assertIn("## Hooks", content, f"Missing Hooks in {filepath}")

            # Word count constraint for story text
            story_match = re.search(r"## Story\n(.*?)(?:$|\n#)", content, re.DOTALL)
            self.assertIsNotNone(story_match, f"Could not parse story text in {filepath}")

            story_text = story_match.group(1).strip()
            word_count = len(story_text.split())

            self.assertGreaterEqual(word_count, 1200, f"Story text is too short ({word_count} words) in {filepath}")
            self.assertLessEqual(word_count, 2500, f"Story text is too long ({word_count} words) in {filepath}")

            # Hook count constraint
            hooks_match = re.search(r"## Hooks\n(.*?)(?:$|\n#)", content, re.DOTALL)
            self.assertIsNotNone(hooks_match, f"Could not parse hooks text in {filepath}")

            hooks_text = hooks_match.group(1).strip()
            hook_lines = [line for line in hooks_text.split("\n") if line.strip() and line.strip().startswith("-")]
            self.assertGreaterEqual(len(hook_lines), 3, f"Not enough hooks found in {filepath}")

if __name__ == '__main__':
    unittest.main()
