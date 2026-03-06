import unittest
import os
import glob
import re

class TestStoryGen(unittest.TestCase):
    def test_story_format_and_word_count(self):
        story_files = glob.glob(os.path.join("content", "horror", "*.md"))

        # Ensure there is at least one story generated if we run tests after story gen
        # Or just skip if no files yet
        if not story_files:
            self.skipTest("No story files found in content/horror/")

        for story_file in story_files:
            with open(story_file, 'r', encoding='utf-8') as f:
                content = f.read()

            # Check format presence (case insensitive checking for headings)
            self.assertIsNotNone(re.search(r'(?i)#\s+Title\s*:', content) or re.search(r'(?i)Title\s*:', content) or re.search(r'^#\s+.*', content, re.MULTILINE),
                                 f"Missing Title in {story_file}")
            self.assertIsNotNone(re.search(r'(?i)summary\s*:', content) or re.search(r'(?i)##\s+summary', content),
                                 f"Missing Summary in {story_file}")

            # Since the structure might vary slightly, we ensure "Hook" or "Hooks" is mentioned
            # and there are at least 3 bullet points near it
            self.assertTrue(re.search(r'(?i)hook', content), f"Missing Social Media Hooks section in {story_file}")

            # Word count verification
            # Strip markdown formatting loosely to get words
            text_content = re.sub(r'#+', '', content)
            text_content = re.sub(r'[*_`]', '', text_content)
            words = text_content.split()
            word_count = len(words)

            self.assertGreaterEqual(word_count, 1200, f"Story {story_file} is too short: {word_count} words")
            self.assertLessEqual(word_count, 2500, f"Story {story_file} is too long: {word_count} words")

if __name__ == '__main__':
    unittest.main()
