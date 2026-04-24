import unittest
import os
import glob
import re

class TestStoryGen(unittest.TestCase):
    def test_story_structure(self):
        story_files = glob.glob("content/horror/*.md")
        if not story_files:
            self.skipTest("No story files generated yet.")

        for file_path in story_files:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Check Title
            self.assertIsNotNone(re.search(r'(?:^|\n)#\s+(.+)', content))

            # Check Summary
            self.assertIsNotNone(re.search(r'(?:^|\n)##\s+Summary\n+(.*?)(?:$|\n#)', content, re.DOTALL))

            # Check Hooks
            self.assertIsNotNone(re.search(r'(?:^|\n)##\s+Hooks\n+(.*?)(?:$|\n#)', content, re.DOTALL))

            # Check Word Count (excluding headers approximately)
            words = content.split()
            self.assertGreaterEqual(len(words), 1200, f"{file_path} is too short (less than 1200 words)")
            self.assertLessEqual(len(words), 2600, f"{file_path} is too long (over 2500 words)")

if __name__ == "__main__":
    unittest.main()
