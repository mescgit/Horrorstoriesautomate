import os
import re
import unittest

class TestStoryGen(unittest.TestCase):
    def test_story_structure_and_word_count(self):
        # We will use the story file we plan to generate
        story_file = "content/horror/20231024_the_whispering_shadows.md"

        self.assertTrue(os.path.exists(story_file), f"Story file not found: {story_file}")

        with open(story_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Verify structure
        self.assertIn("# Title", content)
        self.assertIn("## Summary", content)
        self.assertIn("## Story", content)
        self.assertIn("## Hooks", content)

        # Verify hooks section doesn't stop prematurely
        hooks_match = re.search(r'## Hooks\n(.*?)(?:$|\n#)', content, re.DOTALL)
        self.assertIsNotNone(hooks_match, "Hooks section not found or improperly formatted")

        # Verify 3 hooks exist (roughly by checking for bullet points or numbered lists in the hooks section)
        hooks_text = hooks_match.group(1).strip()
        hooks_count = len([line for line in hooks_text.split('\n') if line.strip().startswith('-') or re.match(r'^\d+\.', line.strip())])
        self.assertGreaterEqual(hooks_count, 3, "Should have at least 3 social media hooks")

        # Extract story text to check word count
        # Match from "## Story" to the next section or end of file
        story_match = re.search(r'## Story\n(.*?)(?:\n##|$)', content, re.DOTALL)
        self.assertIsNotNone(story_match, "Story section not found")

        story_text = story_match.group(1).strip()
        word_count = len(story_text.split())

        # Word count between 1200 and 2500
        self.assertGreaterEqual(word_count, 1200, f"Story word count is {word_count}, expected >= 1200")
        self.assertLessEqual(word_count, 2500, f"Story word count is {word_count}, expected <= 2500")

if __name__ == "__main__":
    unittest.main()
