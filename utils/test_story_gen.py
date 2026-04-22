import unittest
import os
import glob
import re

class TestStoryGen(unittest.TestCase):
    def setUp(self):
        self.story_files = glob.glob("content/horror/*.md")
        self.assertTrue(len(self.story_files) > 0, "No story files found in content/horror/")

    def test_story_structure(self):
        for story_file in self.story_files:
            with open(story_file, "r") as f:
                content = f.read()

            # Check Title
            title_pattern = r'(?:^|\n)#\s+(.*?)(?:$|\n#)'
            self.assertIsNotNone(re.search(title_pattern, content, re.DOTALL), f"Missing Title in {story_file}")

            # Check Summary
            summary_pattern = r'(?:^|\n)##\s+Summary\n+(.*?)(?:$|\n#)'
            self.assertIsNotNone(re.search(summary_pattern, content, re.DOTALL), f"Missing Summary in {story_file}")

            # Check Story Text
            story_text_pattern = r'(?:^|\n)##\s+Story Text\n+(.*?)(?:$|\n#)'
            self.assertIsNotNone(re.search(story_text_pattern, content, re.DOTALL), f"Missing Story Text in {story_file}")

            # Check Hooks
            hooks_pattern = r'(?:^|\n)##\s+Hooks\n+(.*?)(?:$|\n#)'
            self.assertIsNotNone(re.search(hooks_pattern, content, re.DOTALL), f"Missing Hooks in {story_file}")

if __name__ == '__main__':
    unittest.main()
