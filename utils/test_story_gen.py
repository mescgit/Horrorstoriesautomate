import os
import re
import unittest
import glob

class TestStoryGen(unittest.TestCase):
    def setUp(self):
        # Find the generated story file
        files = glob.glob('content/horror/*.md')
        self.assertTrue(len(files) > 0, "No generated story file found")
        self.story_file_path = files[0]

        with open(self.story_file_path, 'r') as f:
            self.story_content = f.read()

    def test_story_structure_title(self):
        # Check for title
        match = re.search(r'^#\s+(.*?)\n', self.story_content)
        self.assertIsNotNone(match, "Story missing Title")
        self.assertTrue(len(match.group(1).strip()) > 0, "Title is empty")

    def test_story_structure_summary(self):
        # Check for summary
        match = re.search(r'##\s+Summary\s*\n(.*?)(?:$|\n#)', self.story_content, re.DOTALL)
        self.assertIsNotNone(match, "Story missing Summary section")
        self.assertTrue(len(match.group(1).strip()) > 0, "Summary is empty")

    def test_story_structure_story_text(self):
        # Check for story text
        match = re.search(r'##\s+Story Text\s*\n(.*?)(?:$|\n#)', self.story_content, re.DOTALL)
        self.assertIsNotNone(match, "Story missing Story Text section")

        story_text = match.group(1).strip()
        word_count = len(story_text.split())
        self.assertTrue(1200 <= word_count <= 2500, f"Story text word count {word_count} is not between 1200 and 2500")

    def test_story_structure_hooks(self):
        # Check for hooks
        match = re.search(r'##\s+Hooks\s*\n(.*?)(?:$|\n#)', self.story_content, re.DOTALL)
        self.assertIsNotNone(match, "Story missing Hooks section")

        hooks_text = match.group(1).strip()
        # Find all lines starting with a number and a dot
        hooks = re.findall(r'^\d+\.\s+(.*?)$', hooks_text, re.MULTILINE)
        self.assertEqual(len(hooks), 3, f"Expected 3 hooks, found {len(hooks)}")

if __name__ == '__main__':
    unittest.main()
