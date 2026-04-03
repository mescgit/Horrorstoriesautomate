import unittest
import re
import os

class TestStoryGen(unittest.TestCase):
    def test_story_hooks_parsing(self):
        story_content = """# The Silent Void

## Summary
A terrifying story.

## Story
Once upon a time...

## Hooks
- Hook 1
- Hook 2
- Hook 3
"""
        hooks_match = re.search(r'## Hooks\n(.*?)(?:$|\n#)', story_content, re.DOTALL)
        self.assertIsNotNone(hooks_match)
        hooks_text = hooks_match.group(1).strip()
        self.assertIn("Hook 1", hooks_text)
        self.assertIn("Hook 2", hooks_text)
        self.assertIn("Hook 3", hooks_text)

if __name__ == '__main__':
    unittest.main()
