import os
import re
import unittest

class TestStoryGen(unittest.TestCase):
    def test_story_format(self):
        story_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "content", "horror")
        if not os.path.exists(story_dir):
            self.skipTest("content/horror directory not found")

        files = [f for f in os.listdir(story_dir) if f.endswith(".md")]
        if not files:
            self.skipTest("No story files found to test")

        for file in files:
            filepath = os.path.join(story_dir, file)
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()

            # Verify Title (# <Title>)
            self.assertIsNotNone(re.search(r"^# .+", content), f"Missing title in {file}")

            # Verify Summary
            self.assertIsNotNone(re.search(r"## Summary\n.*?(?:$|\n#)", content, re.DOTALL), f"Missing summary in {file}")

            # Verify Story Text
            self.assertIsNotNone(re.search(r"## Story Text\n.*?(?:$|\n#)", content, re.DOTALL), f"Missing story text in {file}")

            # Verify Hooks
            self.assertIsNotNone(re.search(r"## Hooks\n.*?(?:$|\n#)", content, re.DOTALL), f"Missing hooks in {file}")

if __name__ == '__main__':
    unittest.main()
