import unittest
import os
import re
import glob

class TestStoryGen(unittest.TestCase):
    def test_story_format_and_word_count(self):
        story_files = glob.glob("content/horror/*.md")
        for story_file in story_files:
            with open(story_file, "r") as f:
                content = f.read()

            self.assertIsNotNone(re.search(r"# Title:.*?(?:\n#|$)", content, re.DOTALL), "Title missing")
            self.assertIsNotNone(re.search(r"## Summary\n.*?(?:\n#|$)", content, re.DOTALL), "Summary missing")
            self.assertIsNotNone(re.search(r"## Story Text\n.*?(?:\n#|$)", content, re.DOTALL), "Story Text missing")
            self.assertIsNotNone(re.search(r"## Hooks\n.*?(?:\n#|$)", content, re.DOTALL), "Hooks missing")

            story_text_match = re.search(r"## Story Text\n(.*?)## Hooks", content, re.DOTALL)
            if story_text_match:
                story_text = story_text_match.group(1).strip()
                words = len(story_text.split())
                self.assertTrue(1200 <= words <= 2500, f"Story word count is {words}, not between 1200 and 2500")

if __name__ == "__main__":
    unittest.main()
