import unittest
import os
import re
import glob

class TestStoryGen(unittest.TestCase):
    def test_story_format_and_constraints(self):
        # Find all generated stories
        story_files = glob.glob("content/horror/*.md")

        for file_path in story_files:
            with self.subTest(file=file_path):
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()

                # Check Title
                title_pattern = r'(?:^|\n)#\s+(.*?)(?:$|\n#)'
                self.assertIsNotNone(re.search(title_pattern, content, re.DOTALL), f"Title not found in {file_path}")

                # Check Summary
                summary_pattern = r'(?:^|\n)##\s+Summary\n+(.*?)(?:$|\n#)'
                self.assertIsNotNone(re.search(summary_pattern, content, re.DOTALL), f"Summary not found in {file_path}")

                # Check Story Text length (1,200 - 2,500 words)
                # Word count check is usually handled by `wc -w` externally or we can roughly check here
                words = content.split()
                self.assertTrue(1200 <= len(words) <= 2500, f"Word count {len(words)} is not between 1200 and 2500 in {file_path}")

                # Check Hooks
                hooks_pattern = r'(?:^|\n)##\s+Hooks\n+(.*?)(?:$|\n#)'
                self.assertIsNotNone(re.search(hooks_pattern, content, re.DOTALL), f"Hooks not found in {file_path}")

                hooks_match = re.search(hooks_pattern, content, re.DOTALL)
                if hooks_match:
                    hooks_text = hooks_match.group(1).strip()
                    # Expecting 3 hooks, usually listed as bullet points or numbered lists
                    # Roughly check for at least 3 items
                    hook_lines = [line for line in hooks_text.split('\n') if line.strip().startswith('-') or line.strip().startswith('*') or re.match(r'^\d+\.', line.strip())]
                    self.assertGreaterEqual(len(hook_lines), 3, f"At least 3 hooks are required, found {len(hook_lines)} in {file_path}")

if __name__ == "__main__":
    unittest.main()
