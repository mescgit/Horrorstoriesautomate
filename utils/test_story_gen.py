import unittest
import re
from utils.seed_gen import parse_markdown_sections

class TestStoryGen(unittest.TestCase):
    def test_regex_markdown_sections(self):
        # As directed by memory: When using regex to parse Markdown sections (like '## Hooks') in utils/test_story_gen.py,
        # use (?:$|\n#) to delimit the end of the section to prevent prematurely stopping at hashtags used within the text.

        sample_markdown = """# The House
## Summary
A creepy house.
## Hooks
1. Did you hear that? #scary
2. Who is there? #horror
3. Don't go inside! #creepy
## Other
This should not be included.
"""
        # Test extraction of Hooks section
        hooks_content = parse_markdown_sections(sample_markdown, "Hooks")
        self.assertIsNotNone(hooks_content)

        self.assertIn("1. Did you hear that? #scary", hooks_content)
        self.assertIn("2. Who is there? #horror", hooks_content)
        self.assertIn("3. Don't go inside! #creepy", hooks_content)

        # Ensure that `#scary` and `#horror` didn't prematurely end the match
        self.assertNotIn("## Other", hooks_content)

if __name__ == '__main__':
    unittest.main()
