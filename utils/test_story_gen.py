import unittest
import os
from glob import glob

class TestStoryGen(unittest.TestCase):
    def test_story_format(self):
        story_files = glob("content/horror/*.md")
        if not story_files:
            self.skipTest("No story generated yet.")

        for file_path in story_files:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Check for required sections (basic heuristic)
            self.assertIn("# ", content, "Missing Title section")
            self.assertIn("## Summary", content, "Missing Summary section")
            self.assertIn("## Hooks", content, "Missing Hooks section")

            # Validate word count constraints
            word_count = len(content.split())
            self.assertGreaterEqual(word_count, 1200, f"Word count is {word_count}, expected >= 1200")
            self.assertLessEqual(word_count, 2500, f"Word count is {word_count}, expected <= 2500")

if __name__ == '__main__':
    unittest.main()
