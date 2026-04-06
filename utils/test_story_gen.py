import unittest
import re

class TestStoryGen(unittest.TestCase):
    def test_markdown_parsing_hooks(self):
        content = """# Title
## Summary
This is a summary.
## Story Text
This is the story.
## Hooks
Hook 1
Hook 2
Hook 3"""

        # Test the regex parsing for hooks as per memory instruction
        pattern = r"## Hooks\n(.*?)(?:$|\n#)"
        match = re.search(pattern, content, re.DOTALL)
        self.assertIsNotNone(match)
        self.assertIn("Hook 1", match.group(1))

    def test_markdown_parsing_middle_section(self):
        content = """# Title
## Summary
This is a summary.
## Story Text
This is the story.
## Hooks
Hook 1
Hook 2
Hook 3"""

        pattern = r"## Story Text\n(.*?)(?:$|\n#)"
        match = re.search(pattern, content, re.DOTALL)
        self.assertIsNotNone(match)
        self.assertIn("This is the story.", match.group(1))
        self.assertNotIn("## Hooks", match.group(1))

if __name__ == "__main__":
    unittest.main()
