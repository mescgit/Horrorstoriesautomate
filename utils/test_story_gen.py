import unittest
import os
import re

class TestStoryGen(unittest.TestCase):
    def test_generated_stories(self):
        content_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'content', 'horror')
        if not os.path.exists(content_dir):
            self.skipTest("Content directory does not exist yet.")

        md_files = [f for f in os.listdir(content_dir) if f.endswith('.md')]
        if not md_files:
            self.skipTest("No markdown stories generated yet.")

        for md_file in md_files:
            filepath = os.path.join(content_dir, md_file)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()

            # Verify basic structure
            self.assertIn("Title:", content, f"Missing Title in {md_file}")
            self.assertIn("Summary:", content, f"Missing Summary in {md_file}")
            self.assertIn("Social Media Hooks:", content, f"Missing Social Media Hooks in {md_file}")

            # Word count estimation (simple split by whitespace)
            words = content.split()
            word_count = len(words)
            self.assertGreaterEqual(word_count, 1200, f"Word count too low ({word_count}) in {md_file}")
            self.assertLessEqual(word_count, 2600, f"Word count too high ({word_count}) in {md_file}") # allowed some margin for structure words

if __name__ == '__main__':
    unittest.main()
