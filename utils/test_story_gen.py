import unittest
import os
import glob
import re

class TestStoryGen(unittest.TestCase):
    def test_story_structure(self):
        story_files = glob.glob('content/horror/*.md')
        if not story_files:
            self.skipTest("No story files generated yet")

        for filepath in story_files:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()

            # Verify Title is present
            title_match = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
            self.assertIsNotNone(title_match, f"No Title found in {filepath}")

            # Verify Summary is present
            summary_match = re.search(r'##\s+Summary\n(.*?)(?:$|\n#)', content, re.DOTALL)
            self.assertIsNotNone(summary_match, f"No Summary found in {filepath}")
            self.assertTrue(len(summary_match.group(1).strip()) > 0)

            # Verify Hooks are present
            hooks_match = re.search(r'##\s+Hooks\n(.*?)(?:$|\n#)', content, re.DOTALL)
            self.assertIsNotNone(hooks_match, f"No Hooks found in {filepath}")

            hooks_content = hooks_match.group(1).strip()
            self.assertTrue(len(hooks_content) > 0)
            self.assertTrue(hooks_content.count('-') >= 3 or hooks_content.count('*') >= 3 or '1.' in hooks_content,
                            f"Did not find at least 3 hooks in {filepath}")

            # Verify Story Text is present
            story_match = re.search(r'##\s+Story\n(.*)', content, re.DOTALL)
            self.assertIsNotNone(story_match, f"No Story text found in {filepath}")

            # Rough word count check
            words = content.split()
            self.assertTrue(1200 <= len(words) <= 2500, f"Word count ({len(words)}) is not within 1200-2500 in {filepath}")

if __name__ == '__main__':
    unittest.main()
