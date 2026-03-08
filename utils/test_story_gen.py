import unittest
import os
import glob

class TestStoryGen(unittest.TestCase):
    def test_generated_story_files(self):
        story_files = glob.glob('content/horror/*.md')
        self.assertTrue(len(story_files) > 0, "No markdown files found in content/horror/")

        for filepath in story_files:
            with open(filepath, 'r') as f:
                content = f.read()

            # Check for required sections
            self.assertIn('#', content, "Title missing in story")
            self.assertIn('**Summary:**', content, "Summary missing in story")
            self.assertIn('**Social Media Hooks:**', content, "Social Media Hooks missing in story")

            # Check word count
            word_count = len(content.split())
            self.assertGreaterEqual(word_count, 1200, f"Story {filepath} is less than 1200 words ({word_count} words)")
            self.assertLessEqual(word_count, 2500, f"Story {filepath} is greater than 2500 words ({word_count} words)")

if __name__ == '__main__':
    unittest.main()
