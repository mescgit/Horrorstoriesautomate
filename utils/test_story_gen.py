import unittest
import os
import re

class TestStoryGen(unittest.TestCase):
    def test_story_format(self):
        story_files = [f for f in os.listdir('content/horror') if f.endswith('.md')]
        for story_file in story_files:
            file_path = os.path.join('content/horror', story_file)
            with open(file_path, 'r') as f:
                content = f.read()

            # Test for multiline Title section
            title_pattern = r'(?:^|\n)#\s+Title\n+(.*?)(?:$|\n#)'
            self.assertIsNotNone(re.search(title_pattern, content, re.DOTALL), f"Missing or invalid Title section in {story_file}")

            # Test for multiline Summary section
            summary_pattern = r'(?:^|\n)##\s+Summary\n+(.*?)(?:$|\n#)'
            self.assertIsNotNone(re.search(summary_pattern, content, re.DOTALL), f"Missing or invalid Summary section in {story_file}")

            # Test for multiline Story Text section
            story_text_pattern = r'(?:^|\n)##\s+Story Text\n+(.*?)(?:$|\n#)'
            self.assertIsNotNone(re.search(story_text_pattern, content, re.DOTALL), f"Missing or invalid Story Text section in {story_file}")

            # Test for multiline Hooks section
            hooks_pattern = r'(?:^|\n)##\s+Hooks\n+(.*?)(?:$|\n#)'
            self.assertIsNotNone(re.search(hooks_pattern, content, re.DOTALL), f"Missing or invalid Hooks section in {story_file}")

if __name__ == '__main__':
    unittest.main()
