import unittest
import os
import glob
import re

class TestStoryGen(unittest.TestCase):
    def test_story_format(self):
        story_files = glob.glob("content/horror/*.md")
        if not story_files:
            self.skipTest("No story files found to test.")

        for file_path in story_files:
            with open(file_path, "r") as f:
                content = f.read()

            self.assertIsNotNone(re.search(r"# Title:.*", content), "Missing Title")
            self.assertIsNotNone(re.search(r"## Summary\n.*?(?:$|\n#)", content, re.DOTALL), "Missing Summary")
            self.assertIsNotNone(re.search(r"## Story Text\n.*?(?:$|\n#)", content, re.DOTALL), "Missing Story Text")
            self.assertIsNotNone(re.search(r"## Hooks\n.*?(?:$|\n#)", content, re.DOTALL), "Missing Hooks")

            words = content.split()
            self.assertGreaterEqual(len(words), 1200, f"Story {file_path} too short: {len(words)} words")
            self.assertLessEqual(len(words), 2500, f"Story {file_path} too long: {len(words)} words")

if __name__ == '__main__':
    unittest.main()
