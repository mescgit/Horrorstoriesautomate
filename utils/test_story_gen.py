import unittest
import os
import re

class TestStoryGen(unittest.TestCase):
    def setUp(self):
        self.content_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "content", "horror")

    def test_story_files_format(self):
        # We can test that the stories in content/horror follow the correct formatting constraints
        if not os.path.exists(self.content_dir):
            return

        files = [f for f in os.listdir(self.content_dir) if f.endswith(".md")]
        for file in files:
            filepath = os.path.join(self.content_dir, file)
            with open(filepath, "r") as f:
                content = f.read()

            # Check for Title
            self.assertRegex(content, r"^# .+", f"Missing Title in {file}")

            # Check for Summary
            self.assertIsNotNone(re.search(r"## Summary\n.*?(?:$|\n#)", content, re.DOTALL), f"Missing or invalid Summary in {file}")

            # Check for Story Text
            self.assertIsNotNone(re.search(r"## Story Text\n.*?(?:$|\n#)", content, re.DOTALL), f"Missing or invalid Story Text in {file}")

            # Extract Story Text to verify word count
            story_match = re.search(r"## Story Text\n(.*?)(?:$|\n#)", content, re.DOTALL)
            self.assertIsNotNone(story_match, f"Could not extract Story Text from {file}")
            story_text = story_match.group(1).strip()
            word_count = len(story_text.split())

            self.assertGreaterEqual(word_count, 1200, f"Story text is too short in {file}: {word_count} words")
            self.assertLessEqual(word_count, 2500, f"Story text is too long in {file}: {word_count} words")

            # Check for Hooks
            hooks_match = re.search(r"## Hooks\n(.*)(?:$|\n#)", content, re.DOTALL)
            self.assertIsNotNone(hooks_match, f"Missing or invalid Hooks in {file}")
            hooks_text = hooks_match.group(1).strip()
            hooks = [line for line in hooks_text.split('\n') if line.strip().startswith("-")]
            self.assertEqual(len(hooks), 3, f"Expected 3 hooks in {file}, found {len(hooks)}")

if __name__ == "__main__":
    unittest.main()
