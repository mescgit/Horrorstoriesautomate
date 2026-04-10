import unittest
import os
import re

class TestStoryGen(unittest.TestCase):
    def test_story_format(self):
        horror_dir = os.path.join(os.path.dirname(__file__), "..", "content", "horror")
        if not os.path.exists(horror_dir):
            self.skipTest("content/horror directory does not exist yet")

        story_files = [f for f in os.listdir(horror_dir) if f.endswith('.md')]
        if not story_files:
            self.skipTest("No story files found to test")

        for story_file in story_files:
            file_path = os.path.join(horror_dir, story_file)
            with open(file_path, 'r') as f:
                content = f.read()

            # Verify Title
            self.assertIsNotNone(re.search(r'^# .+', content, re.DOTALL))

            # Verify Summary
            self.assertIsNotNone(re.search(r'## Summary\n.*?(?:$|\n#)', content, re.DOTALL))

            # Verify Story Text
            self.assertIsNotNone(re.search(r'## Story\n.*?(?:$|\n#)', content, re.DOTALL))

            # Verify Hooks
            self.assertIsNotNone(re.search(r'## Hooks\n.*?(?:$|\n#)', content, re.DOTALL))

if __name__ == "__main__":
    unittest.main()
