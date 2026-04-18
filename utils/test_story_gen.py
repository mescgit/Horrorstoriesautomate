import unittest
import os
import re

class TestStoryGen(unittest.TestCase):
    def test_story_format(self):
        story_files = [f for f in os.listdir('content/horror/') if f.endswith('.md')]
        for story_file in story_files:
            filepath = os.path.join('content/horror', story_file)
            with open(filepath, 'r') as f:
                content = f.read()

            # Ensure the story has a Title
            self.assertIsNotNone(re.search(r'^#\s+.+', content, re.MULTILINE))

            # Ensure the story has a Summary
            self.assertIsNotNone(re.search(r'(?:^|\n)##\s+Summary\n+(.*?)(?:$|\n#)', content, re.DOTALL))

            # Ensure the story has Story Text
            self.assertIsNotNone(re.search(r'(?:^|\n)##\s+Story Text\n+(.*?)(?:$|\n#)', content, re.DOTALL))

            # Ensure the story has Hooks
            self.assertIsNotNone(re.search(r'(?:^|\n)##\s+Hooks\n+(.*?)(?:$|\n#)', content, re.DOTALL))

if __name__ == '__main__':
    unittest.main()
