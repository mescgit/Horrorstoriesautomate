import unittest
import os
import re

class TestStoryGen(unittest.TestCase):
    def test_story_format(self):
        # Find the generated story file
        horror_dir = "content/horror"
        files = [f for f in os.listdir(horror_dir) if f.endswith(".md")]
        self.assertTrue(len(files) > 0, "No markdown story file found.")

        story_file = os.path.join(horror_dir, files[0])

        with open(story_file, "r") as f:
            content = f.read()

        # Check for Title
        self.assertIsNotNone(re.search(r'^#\s+(.+)$', content, re.MULTILINE), "Title missing.")

        # Check for Summary
        self.assertIsNotNone(
            re.search(r'(?:^|\n)##\s+Summary\n+(.*?)(?:$|\n#)', content, re.DOTALL),
            "Summary section missing or improperly formatted."
        )

        # Check for Story Text
        self.assertIsNotNone(
            re.search(r'(?:^|\n)##\s+Story Text\n+(.*?)(?:$|\n#)', content, re.DOTALL),
            "Story Text section missing or improperly formatted."
        )

        # Check for Hooks
        hooks_match = re.search(r'(?:^|\n)##\s+Hooks\n+(.*?)(?:$|\n#)', content, re.DOTALL)
        self.assertIsNotNone(hooks_match, "Hooks section missing or improperly formatted.")

        # Verify there are three hooks (bullet points)
        if hooks_match:
            hooks_text = hooks_match.group(1)
            hooks_list = re.findall(r'^\s*-\s+.+', hooks_text, re.MULTILINE)
            self.assertEqual(len(hooks_list), 3, f"Expected 3 hooks, found {len(hooks_list)}")

        # Verify word count (approximate by splitting on whitespace)
        # Using a very basic word count logic to mirror wc -w
        words = content.split()
        self.assertTrue(1200 <= len(words) <= 2500, f"Word count {len(words)} is outside the 1200-2500 range.")

if __name__ == "__main__":
    unittest.main()