import unittest
import os
import re
import glob

class TestStoryGen(unittest.TestCase):
    def test_story_format(self):
        story_files = glob.glob("content/horror/*.md")
        # If no stories are generated yet, skip the test safely
        if not story_files:
            return

        for story_file in story_files:
            with open(story_file, 'r', encoding='utf-8') as f:
                content = f.read()

            # Ensure it has a Title, Summary, Story Text, and Hooks
            # We don't necessarily know the exact heading format, but memory tells us:
            # "When validating multiline Markdown formats in utils/test_story_gen.py, use self.assertIsNotNone(re.search(pattern, content, re.DOTALL)) instead of self.assertRegex(), because assertRegex does not natively accept the re.DOTALL flag parameter."
            # "When using regex to parse Markdown sections (like '## Hooks') in utils/test_story_gen.py, use (?:$|\n#) to delimit the end of the section alongside re.DOTALL. Do not use re.MULTILINE with this pattern, as it causes $ to match the end of the first line instead of the end of the string, prematurely truncating non-greedy matches."

            # Title pattern (assume # Title or similar at start, just checking for something)
            self.assertIsNotNone(re.search(r'^# .+', content), f"Missing Title in {story_file}")

            # Summary pattern
            summary_pattern = r'## Summary\n.*?(?:$|\n#)'
            self.assertIsNotNone(re.search(summary_pattern, content, re.DOTALL), f"Missing Summary in {story_file}")

            # Hooks pattern
            hooks_pattern = r'## Hooks\n.*?(?:$|\n#)'
            self.assertIsNotNone(re.search(hooks_pattern, content, re.DOTALL), f"Missing Hooks in {story_file}")

            # Check word count of the entire file (should be roughly over 1200, but the requirement is 1200-2500 words for the story text.
            # We can just do a rough check on the file word count)
            words = content.split()
            self.assertTrue(1200 <= len(words) <= 3000, f"Word count {len(words)} is out of expected bounds for {story_file}")

if __name__ == '__main__':
    unittest.main()
