import unittest
import os
import re

class TestStoryGen(unittest.TestCase):
    def test_story_format(self):
        # Find the generated story file
        story_dir = "content/horror"
        files = [f for f in os.listdir(story_dir) if f.endswith(".md")]

        # If no story generated yet, skip test
        if not files:
            self.skipTest("No story generated yet")

        story_path = os.path.join(story_dir, files[0])
        with open(story_path, "r") as f:
            content = f.read()

        # Check for Title
        self.assertIsNotNone(re.search(r"^# .+", content))

        # Check for Summary section
        self.assertIsNotNone(re.search(r"## Summary\n.*?(?:$|\n#)", content, re.DOTALL))

        # Check for Story Text section
        self.assertIsNotNone(re.search(r"## Story Text\n.*?(?:$|\n#)", content, re.DOTALL))

        # Check for Hooks section
        self.assertIsNotNone(re.search(r"## Hooks\n.*?(?:$|\n#)", content, re.DOTALL))

if __name__ == '__main__':
    unittest.main()
