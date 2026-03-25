import unittest
import os
import re
import glob

class TestStoryGen(unittest.TestCase):
    def test_story_structure(self):
        story_files = glob.glob('content/horror/*.md')
        if not story_files:
            self.skipTest("No story files found to test.")

        for file_path in story_files:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Check for Title
            self.assertRegex(content, r'^#\s+.+', msg=f"Missing Title in {file_path}")

            # Check for Summary
            self.assertIn("## Summary", content, msg=f"Missing ## Summary in {file_path}")

            # Check for Story Text
            self.assertIn("## Story Text", content, msg=f"Missing ## Story Text in {file_path}")

            # Check for Hooks using specific regex `(?:$|\n#)` with `re.DOTALL`
            hooks_match = re.search(r'## Hooks\s+(.*?)(?:$|\n#)', content, re.DOTALL)
            self.assertIsNotNone(hooks_match, msg=f"Missing ## Hooks section or invalid structure in {file_path}")

            # Simple word count verification for story text
            story_match = re.search(r'## Story Text\s+(.*?)(?:$|\n#)', content, re.DOTALL)
            if story_match:
                story_text = story_match.group(1).strip()
                word_count = len(story_text.split())
                self.assertTrue(1200 <= word_count <= 2500, msg=f"Word count {word_count} in {file_path} is not between 1200 and 2500")

if __name__ == '__main__':
    unittest.main()
