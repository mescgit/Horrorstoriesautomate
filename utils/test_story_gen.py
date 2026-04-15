import unittest
import os
import re

class TestStoryGen(unittest.TestCase):
    def test_story_structure(self):
        story_dir = "content/horror"
        if not os.path.exists(story_dir):
            self.skipTest("No stories generated yet.")

        story_files = [f for f in os.listdir(story_dir) if f.endswith(".md")]
        if not story_files:
            self.skipTest("No stories generated yet.")

        for story_file in story_files:
            with open(os.path.join(story_dir, story_file), "r", encoding="utf-8") as f:
                content = f.read()

            self.assertIsNotNone(re.search(r"^# .+", content, re.MULTILINE), f"Missing Title in {story_file}")

            self.assertIsNotNone(re.search(r"## Summary\n.*?(?:$|\n#)", content, re.DOTALL), f"Missing Summary in {story_file}")

            self.assertIsNotNone(re.search(r"## Story Text\n.*?(?:$|\n#)", content, re.DOTALL), f"Missing Story Text in {story_file}")

            self.assertIsNotNone(re.search(r"## Hooks\n.*?(?:$|\n#)", content, re.DOTALL), f"Missing Hooks in {story_file}")

if __name__ == '__main__':
    unittest.main()
