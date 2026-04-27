import unittest
import os
import glob
import re

class TestStoryGen(unittest.TestCase):
    def test_story_format(self):
        story_files = glob.glob('content/horror/*.md')
        if not story_files:
            self.skipTest("No story files generated yet.")

        for file_path in story_files:
            with open(file_path, 'r') as f:
                content = f.read()

            # Verify Title exists (e.g. # Title)
            self.assertIsNotNone(re.search(r'(?:^|\n)#\s+(.+)', content))

            # Verify Summary section exists
            self.assertIsNotNone(re.search(r'(?:^|\n)##\s+Summary\n+(.*?)(?:$|\n#)', content, re.DOTALL))

            # Verify Story Text section exists
            self.assertIsNotNone(re.search(r'(?:^|\n)##\s+Story Text\n+(.*?)(?:$|\n#)', content, re.DOTALL))

            # Verify Hooks section exists
            self.assertIsNotNone(re.search(r'(?:^|\n)##\s+Hooks\n+(.*?)(?:$|\n#)', content, re.DOTALL))

if __name__ == '__main__':
    unittest.main()
