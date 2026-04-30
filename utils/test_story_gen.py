import unittest
import os
import re

class TestStoryGen(unittest.TestCase):
    def test_story_format_and_word_count(self):
        story_file = "content/horror/20231024_story.md"
        self.assertTrue(os.path.exists(story_file), "Story file does not exist.")

        with open(story_file, "r") as f:
            content = f.read()

        # Validate Title
        self.assertIsNotNone(re.search(r'(?:^|\n)#\s+(.*?)(?:$|\n#)', content, re.DOTALL), "Title missing")

        # Validate Summary
        self.assertIsNotNone(re.search(r'(?:^|\n)##\s+Summary\n+(.*?)(?:$|\n#)', content, re.DOTALL), "Summary missing")

        # Validate Story Text
        story_text_match = re.search(r'(?:^|\n)##\s+Story\n+(.*?)(?:$|\n#)', content, re.DOTALL)
        self.assertIsNotNone(story_text_match, "Story text section missing")

        if story_text_match:
            story_text = story_text_match.group(1).strip()
            word_count = len(story_text.split())
            self.assertGreaterEqual(word_count, 1200, f"Story text is too short: {word_count} words.")
            self.assertLessEqual(word_count, 2500, f"Story text is too long: {word_count} words.")

        # Validate Hooks
        hooks_match = re.search(r'(?:^|\n)##\s+Hooks\n+(.*?)(?:$|\n#)', content, re.DOTALL)
        self.assertIsNotNone(hooks_match, "Hooks section missing")

        if hooks_match:
            hooks_text = hooks_match.group(1).strip()
            hooks = [line for line in hooks_text.split('\n') if line.strip().startswith('-')]
            self.assertGreaterEqual(len(hooks), 3, "Not enough hooks provided.")

if __name__ == "__main__":
    unittest.main()
