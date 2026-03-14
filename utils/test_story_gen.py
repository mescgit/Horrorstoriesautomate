import unittest
import os
import re
import glob

class TestStoryGen(unittest.TestCase):
    def test_story_format(self):
        story_files = glob.glob("content/horror/*.md")
        if not story_files:
            self.skipTest("No story files found to test.")

        for file_path in story_files:
            with open(file_path, 'r') as f:
                content = f.read()

            # Check Title
            self.assertTrue(re.search(r"^#\s+.+", content, re.MULTILINE), f"Missing title in {file_path}")

            # Check Summary
            self.assertTrue(re.search(r"##\s+Summary\n(.*?)(?:$|\n#)", content, re.DOTALL), f"Missing summary in {file_path}")

            # Check Story Text
            story_match = re.search(r"##\s+Story Text\n(.*?)(?:$|\n#)", content, re.DOTALL)
            self.assertTrue(story_match, f"Missing story text in {file_path}")

            if story_match:
                story_text = story_match.group(1).strip()
                word_count = len(story_text.split())
                self.assertGreaterEqual(word_count, 1200, f"Story text in {file_path} is too short ({word_count} words).")
                self.assertLessEqual(word_count, 2500, f"Story text in {file_path} is too long ({word_count} words).")

            # Check Hooks
            hooks_match = re.search(r"##\s+Hooks\n(.*?)(?:$|\n#)", content, re.DOTALL)
            self.assertTrue(hooks_match, f"Missing hooks in {file_path}")
            if hooks_match:
                hooks_text = hooks_match.group(1).strip()
                hooks = [h for h in hooks_text.split('\n') if h.strip().startswith('-')]
                self.assertGreaterEqual(len(hooks), 3, f"Missing 3 social media hooks in {file_path}")

if __name__ == '__main__':
    unittest.main()
