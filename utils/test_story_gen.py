import os
import re
import unittest

class TestStoryGen(unittest.TestCase):
    def setUp(self):
        self.story_file = "content/horror/20231024_story.md"

    def test_story_structure(self):
        if not os.path.exists(self.story_file):
            self.skipTest("Story file not generated yet")

        with open(self.story_file, "r", encoding="utf-8") as f:
            content = f.read()

        # Verify Title
        self.assertTrue(re.search(r"^# .+", content), "Story missing Title")

        # Verify Summary
        self.assertTrue(re.search(r"## Summary\s+.+", content), "Story missing Summary")

        # Verify Story Text
        self.assertTrue(re.search(r"## Story Text\s+.+", content), "Story missing Story Text")

        # Verify Hooks
        hooks_match = re.search(r"## Hooks\s+(.*?)(?:$|\n#)", content, re.DOTALL)
        self.assertIsNotNone(hooks_match, "Story missing Hooks section")
        hooks_text = hooks_match.group(1).strip()

        # Ensure there are 3 hooks
        hooks = [h for h in hooks_text.split('\n') if h.strip()]
        self.assertGreaterEqual(len(hooks), 3, "Story must have at least 3 social media hooks")

    def test_word_count(self):
        if not os.path.exists(self.story_file):
            self.skipTest("Story file not generated yet")

        with open(self.story_file, "r", encoding="utf-8") as f:
            content = f.read()

        # Optional: Extract just the story text for word count
        story_match = re.search(r"## Story Text\s+(.*?)(?:$|\n#)", content, re.DOTALL)
        if story_match:
            story_text = story_match.group(1).strip()
            word_count = len(story_text.split())
        else:
            word_count = len(content.split())

        self.assertGreaterEqual(word_count, 1200, f"Word count is {word_count}, which is less than 1,200")
        self.assertLessEqual(word_count, 2500, f"Word count is {word_count}, which is more than 2,500")

if __name__ == "__main__":
    unittest.main()
