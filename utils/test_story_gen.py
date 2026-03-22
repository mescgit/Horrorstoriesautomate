import unittest
import os
import re
import glob

class TestStoryGen(unittest.TestCase):
    def test_story_format(self):
        story_files = glob.glob('content/horror/*.md')
        if not story_files:
            self.skipTest("No story files found to test.")

        for file_path in story_files:
            with open(file_path, 'r') as f:
                content = f.read()

            # Check Title
            self.assertIsNotNone(re.search(r'^# .+', content, flags=re.MULTILINE), f"Missing title in {file_path}")

            # Check Summary
            summary_match = re.search(r'## Summary\n(.*?)(?:$|\n#)', content, flags=re.DOTALL)
            self.assertIsNotNone(summary_match, f"Missing Summary section in {file_path}")
            self.assertTrue(len(summary_match.group(1).strip()) > 0, f"Empty Summary in {file_path}")

            # Check Story Text
            story_match = re.search(r'## Story Text\n(.*?)(?:$|\n#)', content, flags=re.DOTALL)
            self.assertIsNotNone(story_match, f"Missing Story Text section in {file_path}")
            story_text = story_match.group(1).strip()
            self.assertTrue(len(story_text) > 0, f"Empty Story Text in {file_path}")

            word_count = len(story_text.split())
            self.assertTrue(1200 <= word_count <= 2500, f"Word count ({word_count}) out of bounds in {file_path}")

            # Check Hooks
            hooks_match = re.search(r'## Hooks\n(.*?)(?:$|\n#)', content, flags=re.DOTALL)
            self.assertIsNotNone(hooks_match, f"Missing Hooks section in {file_path}")
            hooks_text = hooks_match.group(1).strip()
            hooks = [h for h in hooks_text.split('\n') if h.strip()]
            self.assertGreaterEqual(len(hooks), 3, f"Not enough hooks in {file_path}")

if __name__ == '__main__':
    unittest.main()
