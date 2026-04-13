import unittest
import os
import glob
import re

class TestStoryGen(unittest.TestCase):
    def test_generated_story_format(self):
        story_files = glob.glob("content/horror/*.md")
        self.assertTrue(len(story_files) > 0, "No story files generated")

        for file_path in story_files:
            with open(file_path, "r") as f:
                content = f.read()

            # Check Title
            self.assertIsNotNone(re.search(r"^# .+", content), "Missing Title")

            # Check Summary
            self.assertIsNotNone(re.search(r"## Summary\s+(.*?)(?:$|\n#)", content, re.DOTALL), "Missing Summary")

            # Check Story Text
            self.assertIsNotNone(re.search(r"## Story Text\s+(.*?)(?:$|\n#)", content, re.DOTALL), "Missing Story Text")

            # Check Hooks
            self.assertIsNotNone(re.search(r"## Hooks\s+(.*?)(?:$|\n#)", content, re.DOTALL), "Missing Hooks")

            # Check word count of Story Text specifically, or just overall content
            # Let's extract the story text
            story_match = re.search(r"## Story Text\s+(.*?)(?:$|\n#)", content, re.DOTALL)
            story_text = story_match.group(1).strip()
            word_count = len(story_text.split())

            self.assertTrue(1200 <= word_count <= 2500, f"Word count {word_count} is out of bounds (1200-2500) for file {file_path}")

if __name__ == "__main__":
    unittest.main()
