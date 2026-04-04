import unittest
import os
import re

class TestStoryGen(unittest.TestCase):
    def test_generated_story_format(self):
        # We need to find the story that was generated.
        # Assuming the generated file is the only one or we just pick the latest one in content/horror/
        horror_dir = "content/horror"
        if not os.path.exists(horror_dir):
            self.skipTest(f"Directory {horror_dir} not found. Cannot verify story format.")

        files = [f for f in os.listdir(horror_dir) if f.endswith(".md")]
        if not files:
            self.skipTest(f"No generated markdown files found in {horror_dir}.")

        # Sort by latest
        files.sort(reverse=True)
        latest_story_path = os.path.join(horror_dir, files[0])

        with open(latest_story_path, "r") as f:
            content = f.read()

        # Verify required sections are present
        self.assertIn("# Title:", content, "Story missing Title section")
        self.assertIn("## Summary", content, "Story missing Summary section")
        self.assertIn("## Story Text", content, "Story missing Story Text section")
        self.assertIn("## Hooks", content, "Story missing Hooks section")

        # Parse Story Text block
        story_text_match = re.search(r"## Story Text\n(.*?)(?:$|\n#)", content, re.DOTALL)
        self.assertIsNotNone(story_text_match, "Failed to parse Story Text content")

        story_text = story_text_match.group(1).strip()

        # Split into words to verify word count
        words = story_text.split()
        word_count = len(words)

        self.assertTrue(
            1200 <= word_count <= 2500,
            f"Story word count {word_count} is outside the allowed range of 1,200 to 2,500 words."
        )

if __name__ == "__main__":
    unittest.main()
