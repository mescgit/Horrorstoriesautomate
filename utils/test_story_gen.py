import unittest
import re

class TestStoryGen(unittest.TestCase):
    def test_markdown_parsing_regex(self):
        # Simulation of parsing a markdown section
        markdown_text = "## Hooks\nHook 1\nHook 2\n# Another Section\nMore text"

        # Test the specific regex mentioned in memory
        pattern = re.compile(r'## Hooks\s*(.*?)(?:$|\n#)', re.DOTALL)
        match = pattern.search(markdown_text)

        self.assertIsNotNone(match)
        self.assertEqual(match.group(1).strip(), "Hook 1\nHook 2")

if __name__ == '__main__':
    unittest.main()
