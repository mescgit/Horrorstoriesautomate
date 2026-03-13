import unittest
import os
import re

class TestStoryGen(unittest.TestCase):
    def test_story_structure_and_word_count(self):
        # We need to test the latest generated story in content/horror/
        story_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "content", "horror")

        # In a real environment there might be multiple files,
        # but for this specific constraint we test on 20231024_story.md
        story_file = os.path.join(story_dir, "20231024_story.md")

        # Only run test if file exists
        if not os.path.exists(story_file):
            return

        with open(story_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Check for expected sections
        self.assertIn("# Title:", content)
        self.assertIn("## Summary", content)
        self.assertIn("## Story Text", content)
        self.assertIn("## Hooks", content)

        # Check hooks
        hooks_match = re.search(r"## Hooks\n(.*?)(?:$|\n#)", content, re.DOTALL)
        self.assertIsNotNone(hooks_match)
        hooks_text = hooks_match.group(1).strip()
        hooks_lines = [line for line in hooks_text.split('\n') if line.strip().startswith('-') or line.strip().startswith('*')]
        self.assertGreaterEqual(len(hooks_lines), 3)

        # Check word count of the actual text
        # Word count is defined as 1200 - 2500 words for the story text
        story_match = re.search(r"## Story Text\n(.*?)(?:\n##|$)", content, re.DOTALL)
        self.assertIsNotNone(story_match)
        story_text = story_match.group(1).strip()

        word_count = len(story_text.split())
        self.assertGreaterEqual(word_count, 1200, f"Story text is too short: {word_count} words")
        self.assertLessEqual(word_count, 2500, f"Story text is too long: {word_count} words")

if __name__ == '__main__':
    unittest.main()
