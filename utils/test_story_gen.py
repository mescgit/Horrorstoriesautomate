import unittest
import re
import os

class TestStoryGen(unittest.TestCase):
    def test_markdown_parsing(self):
        # A mock markdown story representing valid output
        story_content = """# The Whispering Shadows

## Summary
A summary of the story goes here.

## Story Text
The actual story content is right here.
It spans multiple lines.

## Hooks
- Hook 1
- Hook 2
- Hook 3
"""
        # Test Title
        title_match = re.search(r'^#\s+(.+)$', story_content, re.MULTILINE)
        self.assertIsNotNone(title_match)
        self.assertEqual(title_match.group(1).strip(), "The Whispering Shadows")

        # Test Summary
        summary_pattern = r'##\s*Summary\s*\n(.*?)(?:$|\n#)'
        summary_match = re.search(summary_pattern, story_content, re.DOTALL)
        self.assertIsNotNone(summary_match)
        self.assertTrue("A summary of the story goes here." in summary_match.group(1))

        # Test Story Text
        story_pattern = r'##\s*Story Text\s*\n(.*?)(?:$|\n#)'
        story_match = re.search(story_pattern, story_content, re.DOTALL)
        self.assertIsNotNone(story_match)
        self.assertTrue("The actual story content is right here." in story_match.group(1))
        self.assertTrue("It spans multiple lines." in story_match.group(1))

        # Test Hooks
        hooks_pattern = r'##\s*Hooks\s*\n(.*?)(?:$|\n#)'
        hooks_match = re.search(hooks_pattern, story_content, re.DOTALL)
        self.assertIsNotNone(hooks_match)
        self.assertTrue("- Hook 1" in hooks_match.group(1))

if __name__ == '__main__':
    unittest.main()
