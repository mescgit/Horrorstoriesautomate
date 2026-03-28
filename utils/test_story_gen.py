import unittest
import os
import re

class TestStoryGen(unittest.TestCase):
    def test_generated_story_format(self):
        content_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "content", "horror")
        if not os.path.exists(content_dir):
            self.skipTest("No content directory yet")

        stories = [f for f in os.listdir(content_dir) if f.endswith(".md")]
        if not stories:
            self.skipTest("No stories generated yet")

        for story_file in stories:
            with open(os.path.join(content_dir, story_file), 'r', encoding='utf-8') as f:
                content = f.read()

                # Check for required sections
                self.assertIn("# Title", content, f"Title section missing in {story_file}")
                self.assertIn("## Summary", content, f"Summary section missing in {story_file}")
                self.assertIn("## Story", content, f"Story section missing in {story_file}")
                self.assertIn("## Hooks", content, f"Hooks section missing in {story_file}")

                # Extract story text
                story_match = re.search(r'## Story\n+(.*?)(?:$|\n#)', content, re.DOTALL)
                self.assertIsNotNone(story_match, f"Could not extract story text from {story_file}")

                story_text = story_match.group(1).strip()
                word_count = len(story_text.split())

                # Verify word count is roughly in limits
                self.assertTrue(1200 <= word_count <= 2500, f"Story word count {word_count} not in 1200-2500 range in {story_file}")

                # Extract hooks
                hooks_match = re.search(r'## Hooks\n+(.*?)(?:$|\n#)', content, re.DOTALL)
                self.assertIsNotNone(hooks_match, f"Could not extract hooks from {story_file}")

                hooks_text = hooks_match.group(1).strip()
                hooks = [h for h in hooks_text.split('\n') if h.strip().startswith('-')]
                self.assertEqual(len(hooks), 3, f"Expected 3 hooks, found {len(hooks)} in {story_file}")

if __name__ == '__main__':
    unittest.main()
