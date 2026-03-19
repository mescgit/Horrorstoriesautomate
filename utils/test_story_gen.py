import os
import re
import unittest
import glob

class TestStoryGen(unittest.TestCase):
    def test_story_format(self):
        story_files = glob.glob("content/horror/*.md")

        for file_path in story_files:
            with open(file_path, "r") as f:
                content = f.read()

            # Check for Title
            self.assertRegex(content, r"^# .+")

            # Check for Summary
            self.assertRegex(content, r"## Summary\n")
            summary_match = re.search(r"## Summary\n(.*?)(?:$|\n#)", content, re.DOTALL)
            self.assertIsNotNone(summary_match)
            self.assertTrue(len(summary_match.group(1).strip()) > 0)

            # Check for Story Text
            self.assertRegex(content, r"## Story\n")
            story_match = re.search(r"## Story\n(.*?)(?:$|\n#)", content, re.DOTALL)
            self.assertIsNotNone(story_match)
            story_text = story_match.group(1).strip()
            self.assertTrue(len(story_text) > 0)

            # Check for word count (between 1200 and 2500)
            word_count = len(story_text.split())
            self.assertTrue(1200 <= word_count <= 2500, f"Word count {word_count} is out of bounds for {file_path}")

            # Check for Hooks
            self.assertRegex(content, r"## Hooks\n")
            hooks_match = re.search(r"## Hooks\n(.*?)(?:$|\n#)", content, re.DOTALL)
            self.assertIsNotNone(hooks_match)
            hooks_text = hooks_match.group(1).strip()
            hooks = [hook for hook in hooks_text.split('\n') if hook.strip()]
            self.assertTrue(len(hooks) >= 3, f"Expected at least 3 hooks, found {len(hooks)} in {file_path}")

if __name__ == "__main__":
    unittest.main()
