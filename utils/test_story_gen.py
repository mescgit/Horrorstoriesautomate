import unittest
import os
import re

class TestStoryGen(unittest.TestCase):
    def test_story_structure(self):
        story_path = "content/horror/20231024_story.md"
        self.assertTrue(os.path.exists(story_path), f"Story file not found at {story_path}")

        with open(story_path, "r") as f:
            content = f.read()

        # Check for Title
        title_pattern = r'(?:^|\n)#\s+(.*?)(?:$|\n)'
        self.assertIsNotNone(re.search(title_pattern, content, re.DOTALL), "Title section missing or incorrectly formatted")

        # Check for Summary
        summary_pattern = r'(?:^|\n)##\s+Summary\n+(.*?)(?:$|\n#)'
        self.assertIsNotNone(re.search(summary_pattern, content, re.DOTALL), "Summary section missing or incorrectly formatted")

        # Check for Story Text
        story_text_pattern = r'(?:^|\n)##\s+Story Text\n+(.*?)(?:$|\n#)'
        self.assertIsNotNone(re.search(story_text_pattern, content, re.DOTALL), "Story Text section missing or incorrectly formatted")

        # Check for Hooks
        hooks_pattern = r'(?:^|\n)##\s+Hooks\n+(.*?)(?:$|\n#)'
        self.assertIsNotNone(re.search(hooks_pattern, content, re.DOTALL), "Hooks section missing or incorrectly formatted")

if __name__ == "__main__":
    unittest.main()
