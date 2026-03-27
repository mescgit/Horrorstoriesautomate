import unittest
import re

def parse_markdown_section(text, section_header):
    # This uses the specified regex memory to delimit sections properly
    pattern = rf"##\s+{section_header}\s*\n(.*?)(?:$|\n#)"
    match = re.search(pattern, text, re.DOTALL)
    if match:
        return match.group(1).strip()
    return None

class TestStoryGen(unittest.TestCase):
    def test_parse_markdown_section(self):
        markdown_text = """# Title: The Dark Room
## Summary
A spooky story about a dark room.
## Story Text
It was very dark.
I couldn't see anything.
## Hooks
- Dark room!
- So spooky!
- Ahhh!"""

        summary = parse_markdown_section(markdown_text, "Summary")
        self.assertEqual(summary, "A spooky story about a dark room.")

        story_text = parse_markdown_section(markdown_text, "Story Text")
        self.assertEqual(story_text, "It was very dark.\nI couldn't see anything.")

        hooks = parse_markdown_section(markdown_text, "Hooks")
        self.assertEqual(hooks, "- Dark room!\n- So spooky!\n- Ahhh!")

    def test_parse_markdown_section_not_found(self):
        markdown_text = "# Title\n## Summary\nText"
        hooks = parse_markdown_section(markdown_text, "Hooks")
        self.assertIsNone(hooks)

if __name__ == "__main__":
    unittest.main()
