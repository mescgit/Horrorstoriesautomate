import os
import re
import unittest

class TestStoryGen(unittest.TestCase):
    def test_story_files_format(self):
        content_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "content", "horror")
        if not os.path.exists(content_dir):
            self.skipTest("No content/horror directory found.")

        story_files = [f for f in os.listdir(content_dir) if f.endswith(".md")]
        if not story_files:
            self.skipTest("No story files found to test.")

        for story_file in story_files:
            file_path = os.path.join(content_dir, story_file)
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()

            # Ensure all sections are present
            self.assertIn("# Title:", content, f"Missing Title in {story_file}")
            self.assertIn("## Summary", content, f"Missing Summary in {story_file}")
            self.assertIn("## Story Text", content, f"Missing Story Text in {story_file}")
            self.assertIn("## Hooks", content, f"Missing Hooks in {story_file}")

            # Check story text length (between 1200 and 2500 words)
            # Find the story text block
            match = re.search(r'## Story Text\s*(.*?)(?:$|\n#)', content, re.DOTALL)
            self.assertIsNotNone(match, f"Could not parse story text in {story_file}")
            story_text = match.group(1).strip()
            word_count = len(story_text.split())

            self.assertGreaterEqual(word_count, 1200, f"Story too short in {story_file}: {word_count} words")
            self.assertLessEqual(word_count, 2500, f"Story too long in {story_file}: {word_count} words")

            # Check hooks
            match = re.search(r'## Hooks\s*(.*?)(?:$|\n#)', content, re.DOTALL)
            self.assertIsNotNone(match, f"Could not parse hooks in {story_file}")
            hooks_text = match.group(1).strip()

            # Count the number of non-empty lines in hooks (assuming each hook is on a new line, e.g., bullet point or number)
            hook_lines = [line for line in hooks_text.split('\n') if line.strip()]
            self.assertGreaterEqual(len(hook_lines), 3, f"Need at least 3 hooks in {story_file}")

if __name__ == "__main__":
    unittest.main()
