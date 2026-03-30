import unittest
import os
import re

class TestStoryStructure(unittest.TestCase):
    def setUp(self):
        # Find all markdown files in content/horror/
        self.story_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'content', 'horror')
        self.story_files = []
        if os.path.exists(self.story_dir):
            for file in os.listdir(self.story_dir):
                if file.endswith('.md'):
                    self.story_files.append(os.path.join(self.story_dir, file))

    def test_story_structure(self):
        # We only need to check the stories if there are any
        for filepath in self.story_files:
            with self.subTest(file=filepath):
                with open(filepath, 'r') as f:
                    content = f.read()

                # Check for Title
                self.assertRegex(content, r'^# .+')

                # Check for Summary
                self.assertIn('## Summary', content)
                summary_match = re.search(r'## Summary\n(.*?)(?:$|\n#)', content, re.DOTALL)
                self.assertIsNotNone(summary_match, "Summary section is missing or empty")
                self.assertTrue(len(summary_match.group(1).strip()) > 0, "Summary content is empty")

                # Check for Story Text
                self.assertIn('## Story', content)
                story_match = re.search(r'## Story\n(.*?)(?:$|\n#)', content, re.DOTALL)
                self.assertIsNotNone(story_match, "Story section is missing or empty")
                story_text = story_match.group(1).strip()
                self.assertTrue(len(story_text) > 0, "Story content is empty")

                # Verify Word Count
                word_count = len(re.findall(r'\b\w+\b', story_text))
                self.assertGreaterEqual(word_count, 1200, f"Story word count is {word_count}, which is less than 1200")
                self.assertLessEqual(word_count, 2500, f"Story word count is {word_count}, which is greater than 2500")

                # Check for 3 Hooks
                self.assertIn('## Hooks', content)
                hooks_match = re.search(r'## Hooks\n(.*?)(?:$|\n#)', content, re.DOTALL)
                self.assertIsNotNone(hooks_match, "Hooks section is missing or empty")
                hooks_text = hooks_match.group(1).strip()
                hooks_list = [line for line in hooks_text.split('\n') if line.strip().startswith('-')]
                self.assertGreaterEqual(len(hooks_list), 3, "There should be at least 3 hooks")

if __name__ == '__main__':
    unittest.main()
