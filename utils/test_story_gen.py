import os
import re
import unittest


class TestStoryGen(unittest.TestCase):
    def setUp(self):
        self.horror_dir = os.path.join("content", "horror")
        os.makedirs(self.horror_dir, exist_ok=True)

    def test_story_structure_and_hooks(self):
        # Find the generated story file
        files = [f for f in os.listdir(self.horror_dir) if f.endswith(".md")]
        if not files:
            self.skipTest("No generated stories found.")

        # Let's check the most recent one
        latest_file = sorted(files, reverse=True)[0]
        filepath = os.path.join(self.horror_dir, latest_file)

        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()

        # Check for title
        self.assertTrue(re.search(r"^# .+", content, re.MULTILINE), "Story must have a Title.")

        # Check for summary
        self.assertTrue(re.search(r"^## Summary", content, re.MULTILINE), "Story must have a Summary section.")

        # Check for story text
        self.assertTrue(re.search(r"^## Story", content, re.MULTILINE), "Story must have a Story section.")

        # Check for hooks using the exact regex required by memory
        hooks_match = re.search(r"## Hooks\n(.*?)(?:$|\n#)", content, re.DOTALL)
        self.assertIsNotNone(hooks_match, "Story must have a Hooks section.")

        # Check there are 3 hooks
        if hooks_match:
            hooks_text = hooks_match.group(1).strip()
            # Simple check: at least 3 bullet points or numbered items
            bullets = re.findall(r"^[*-]|\d+\.", hooks_text, re.MULTILINE)
            self.assertGreaterEqual(len(bullets), 3, "Story must have at least 3 social media hooks.")

    def test_word_count(self):
        files = [f for f in os.listdir(self.horror_dir) if f.endswith(".md")]
        if not files:
            self.skipTest("No generated stories found.")

        latest_file = sorted(files, reverse=True)[0]
        filepath = os.path.join(self.horror_dir, latest_file)

        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()

        word_count = len(content.split())
        self.assertTrue(1200 <= word_count <= 2500, f"Word count {word_count} is not within 1200-2500.")

if __name__ == "__main__":
    unittest.main()
