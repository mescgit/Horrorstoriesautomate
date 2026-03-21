import unittest
import os
import re

class TestStoryGen(unittest.TestCase):
    def test_story_format(self):
        story_files = [f for f in os.listdir('content/horror') if f.endswith('.md')]
        if not story_files:
            self.skipTest("No story files found to test.")

        for file in story_files:
            filepath = os.path.join('content/horror', file)
            with open(filepath, 'r') as f:
                content = f.read()

            # The exact sections required
            # Must include Title, Summary, Story Text, and three hooks.

            # Check for title
            self.assertTrue(re.search(r'^#\s+.+', content), f"Missing Title in {file}")

            # Check for summary
            summary_match = re.search(r'##\s+Summary\s*(.*?)(?:$|\n#)', content, re.DOTALL)
            self.assertTrue(summary_match, f"Missing Summary section in {file}")
            self.assertTrue(len(summary_match.group(1).strip()) > 0, f"Empty Summary in {file}")

            # Check for Story Text
            story_match = re.search(r'##\s+Story Text\s*(.*?)(?:$|\n#)', content, re.DOTALL)
            self.assertTrue(story_match, f"Missing Story Text section in {file}")
            story_text = story_match.group(1).strip()
            self.assertTrue(len(story_text) > 0, f"Empty Story Text in {file}")

            word_count = len(story_text.split())
            self.assertTrue(1200 <= word_count <= 2500, f"Word count {word_count} is out of bounds (1200-2500) in {file}")

            # Check for hooks
            hooks_match = re.search(r'##\s+Hooks\s*(.*?)(?:$|\n#)', content, re.DOTALL)
            self.assertTrue(hooks_match, f"Missing Hooks section in {file}")
            hooks_text = hooks_match.group(1).strip()

            # Very basic check to ensure there are likely 3 items (e.g. bullet points or numbers)
            lines = [line.strip() for line in hooks_text.split('\n') if line.strip()]
            self.assertGreaterEqual(len(lines), 3, f"Expected at least 3 hooks in {file}")

if __name__ == '__main__':
    unittest.main()
