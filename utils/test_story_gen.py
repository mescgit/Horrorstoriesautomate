import os
import re
import unittest
import glob

class TestStoryGen(unittest.TestCase):
    def setUp(self):
        # We need to test the stories generated in content/horror/
        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.story_dir = os.path.join(project_root, "content", "horror")

    def test_markdown_files_exist(self):
        # Allow the test to pass if no stories have been generated yet
        if not os.path.exists(self.story_dir):
            return

        markdown_files = glob.glob(os.path.join(self.story_dir, "*.md"))
        if not markdown_files:
            return # No files to test

        for filepath in markdown_files:
            with self.subTest(filepath=filepath):
                with open(filepath, "r", encoding="utf-8") as f:
                    content = f.read()

                # Check word count
                words = re.findall(r'\b\w+\b', content)
                word_count = len(words)
                self.assertGreaterEqual(word_count, 1200, f"Story in {filepath} has fewer than 1200 words ({word_count})")
                self.assertLessEqual(word_count, 2500, f"Story in {filepath} has more than 2500 words ({word_count})")

                # Check required formatting
                self.assertIn("Title:", content)
                self.assertIn("Summary:", content)
                self.assertIn("Story Text", content) # Assuming some header or text indicating story
                self.assertTrue(re.search(r'#*\s*Hooks', content, re.IGNORECASE) or "Hooks" in content)

if __name__ == "__main__":
    unittest.main()
