import unittest
import os
import re

class TestStoryGen(unittest.TestCase):
    def test_markdown_structure(self):
        story_dir = "content/horror"
        if not os.path.exists(story_dir):
            self.skipTest("Story directory does not exist yet")

        files = [f for f in os.listdir(story_dir) if f.endswith(".md")]
        if not files:
            self.skipTest("No story files found")

        for filename in files:
            filepath = os.path.join(story_dir, filename)
            with open(filepath, "r") as f:
                content = f.read()

            # Check Title
            self.assertIsNotNone(re.search(r'(?:^|\n)#\s+(.*?)(?:$|\n#)', content, re.DOTALL), f"Title missing in {filename}")

            # Check Summary
            self.assertIsNotNone(re.search(r'(?:^|\n)##\s+Summary\n+(.*?)(?:$|\n#)', content, re.DOTALL), f"Summary missing in {filename}")

            # Check Story Text (just basic check for presence, word count is done separately)
            self.assertIsNotNone(re.search(r'(?:^|\n)##\s+Story\n+(.*?)(?:$|\n#)', content, re.DOTALL), f"Story missing in {filename}")

            # Check Hooks
            self.assertIsNotNone(re.search(r'(?:^|\n)##\s+Hooks\n+(.*?)(?:$|\n#)', content, re.DOTALL), f"Hooks missing in {filename}")

if __name__ == "__main__":
    unittest.main()
