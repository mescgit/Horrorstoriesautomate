import unittest
import os
import re

class TestStoryGen(unittest.TestCase):
    def test_story_format(self):
        story_files = [f for f in os.listdir("content/horror") if f.endswith(".md")]
        if not story_files:
            self.skipTest("No story files found to test.")

        for file in story_files:
            filepath = os.path.join("content/horror", file)
            with open(filepath, "r") as f:
                content = f.read()

            # Verify Title exists
            title_pattern = r'(?:^|\n)#\s+(.*?)(?:$|\n#)'
            self.assertIsNotNone(re.search(title_pattern, content, re.DOTALL), f"Missing Title in {file}")

            # Verify Summary exists
            summary_pattern = r'(?:^|\n)##\s+Summary\n+(.*?)(?:$|\n#)'
            self.assertIsNotNone(re.search(summary_pattern, content, re.DOTALL), f"Missing Summary in {file}")

            # Verify Story Text exists
            story_pattern = r'(?:^|\n)##\s+Story\n+(.*?)(?:$|\n#)'
            self.assertIsNotNone(re.search(story_pattern, content, re.DOTALL), f"Missing Story Text in {file}")

            # Verify Hooks exists
            hooks_pattern = r'(?:^|\n)##\s+Hooks\n+(.*?)(?:$|\n#)'
            self.assertIsNotNone(re.search(hooks_pattern, content, re.DOTALL), f"Missing Hooks in {file}")

if __name__ == '__main__':
    unittest.main()
