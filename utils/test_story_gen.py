import unittest
import os
import glob
import re

class TestStoryGen(unittest.TestCase):
    def test_stories_exist(self):
        story_files = glob.glob("content/horror/*.md")
        self.assertTrue(len(story_files) > 0, "No stories found in content/horror/")

    def test_story_structure_and_word_count(self):
        story_files = glob.glob("content/horror/*.md")
        for filepath in story_files:
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()

            self.assertIn("## Summary", content)
            self.assertIn("## Story", content)
            self.assertIn("## Hooks", content)

            # Extract story section
            story_match = re.search(r'## Story\s+(.*?)(?:$|\n#)', content, re.DOTALL)
            self.assertIsNotNone(story_match, f"Could not extract Story section from {filepath}")
            story_text = story_match.group(1).strip()

            # Word count
            words = story_text.split()
            word_count = len(words)
            self.assertTrue(1200 <= word_count <= 2500, f"Story {filepath} word count {word_count} is out of bounds (1200-2500)")

            # Check hooks
            hooks_match = re.search(r'## Hooks\s+(.*?)(?:$|\n#)', content, re.DOTALL)
            self.assertIsNotNone(hooks_match, f"Could not extract Hooks section from {filepath}")
            hooks_text = hooks_match.group(1).strip()
            hooks = [h for h in hooks_text.split('\n') if h.strip().startswith('-') or h.strip().startswith('*') or re.match(r'^\d+\.', h.strip())]
            self.assertTrue(len(hooks) >= 3, f"Expected at least 3 hooks in {filepath}, found {len(hooks)}")

if __name__ == '__main__':
    unittest.main()
