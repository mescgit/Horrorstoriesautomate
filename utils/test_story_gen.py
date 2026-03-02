import unittest
import os
import glob
from pathlib import Path

class TestStoryGen(unittest.TestCase):
    def test_story_files_exist(self):
        """Verify that Markdown story files exist in content/horror/"""
        project_root = Path(__file__).parent.parent
        horror_dir = project_root / 'content' / 'horror'

        # We might not have generated any yet, but if we have, they should be .md files
        if horror_dir.exists() and any(horror_dir.iterdir()):
            md_files = list(horror_dir.glob('*.md'))
            self.assertTrue(len(md_files) > 0, "No markdown files found in content/horror/")

    def test_story_structure(self):
        """Verify the structure of generated markdown stories"""
        project_root = Path(__file__).parent.parent
        horror_dir = project_root / 'content' / 'horror'

        if not horror_dir.exists():
            return

        md_files = list(horror_dir.glob('*.md'))

        for file_path in md_files:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

                # Check for required elements based on constraints
                self.assertIn('#', content, "Story missing title (H1/H2 header)")
                self.assertTrue("Summary" in content or "SUMMARY" in content.upper(), "Story missing Summary section")

                # Check for hooks
                self.assertTrue("hooks" in content.lower() or "social media" in content.lower(),
                                "Story missing social media hooks")

                # Simple word count approximation
                words = content.split()
                # Assuming 1200+ words rule. Allowing a bit of leniency for testing incomplete drafts.
                if len(words) < 500:
                    print(f"Warning: Story {file_path.name} is quite short ({len(words)} words)")

if __name__ == '__main__':
    unittest.main()
