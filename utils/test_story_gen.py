import unittest
import os
import re
import glob

class TestStoryGen(unittest.TestCase):
    def get_latest_story(self):
        story_files = glob.glob('content/horror/*.md')
        if not story_files:
            return None
        return max(story_files, key=os.path.getctime)

    def test_markdown_format(self):
        latest_story = self.get_latest_story()
        if not latest_story:
            self.skipTest("No story found to test format.")

        with open(latest_story, 'r') as f:
            content = f.read()

        # Check for Title, Summary, Story Text, Hooks
        self.assertIn("# ", content)
        self.assertIn("## Summary", content)
        self.assertIn("## Story Text", content)
        self.assertIn("## Hooks", content)

    def test_hooks_parsing(self):
        latest_story = self.get_latest_story()
        if not latest_story:
            self.skipTest("No story found to test hooks.")

        with open(latest_story, 'r') as f:
            content = f.read()

        # Use re.DOTALL and (?:$|\n#) to match the Hooks section properly
        pattern = r"## Hooks\n(.*?)(?:$|\n#)"
        match = re.search(pattern, content, re.DOTALL)
        self.assertIsNotNone(match)

        hooks_text = match.group(1).strip()
        hooks = [line.strip() for line in hooks_text.split('\n') if line.strip().startswith('-')]

        self.assertEqual(len(hooks), 3, "There should be exactly 3 hooks.")

if __name__ == '__main__':
    unittest.main()
