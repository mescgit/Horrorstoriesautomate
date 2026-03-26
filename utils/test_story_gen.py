import unittest
import os
import glob
import re

class TestStoryGen(unittest.TestCase):
    def test_story_formats(self):
        story_files = glob.glob("content/horror/*.md")

        for file_path in story_files:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()

            self.assertIn("## Title", content)
            self.assertIn("## Summary", content)
            self.assertIn("## Story", content)
            self.assertIn("## Hooks", content)

            hooks_match = re.search(r"## Hooks\n(.*?)(?:$|\n#)", content, re.DOTALL)
            self.assertIsNotNone(hooks_match, f"Could not find Hooks section in {file_path}")

            hooks_text = hooks_match.group(1).strip()
            hook_lines = [line for line in hooks_text.split("\n") if line.strip() and not line.strip().startswith("#")]

            # There can be empty lines between hooks, but we want to count the non-empty lines that are list items or just text.
            # Actually, let's just count list items or non-empty strings.
            # Just count lines that start with - or * or are just numbers, or just split by non-empty and count.
            # The simplest way is to assume at least 3 non-empty lines in the hooks section.
            self.assertGreaterEqual(len(hook_lines), 3, f"Expected at least 3 hooks in {file_path}")

            words = content.split()
            self.assertGreaterEqual(len(words), 1200, f"Word count too low in {file_path}: {len(words)}")
            self.assertLessEqual(len(words), 2500, f"Word count too high in {file_path}: {len(words)}")

if __name__ == '__main__':
    unittest.main()
