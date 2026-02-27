import unittest
import os
import shutil
import tempfile
import datetime
from utils.story_gen import generate_story_content, save_story, slugify

class TestStoryGen(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.mkdtemp()
        # Override the CONTENT_DIR for testing purposes by patching the module attribute if needed
        # Or just checking if the file is created in the expected place.
        # But wait, `save_story` uses `CONTENT_DIR` global. I should probably refactor `save_story` to accept a dir
        # or mock it. For now, I'll mock `utils.story_gen.CONTENT_DIR`.

        # Monkey patch CONTENT_DIR in the imported module
        import utils.story_gen
        self.original_content_dir = utils.story_gen.CONTENT_DIR
        utils.story_gen.CONTENT_DIR = self.test_dir

    def tearDown(self):
        import utils.story_gen
        utils.story_gen.CONTENT_DIR = self.original_content_dir
        shutil.rmtree(self.test_dir)

    def test_slugify(self):
        self.assertEqual(slugify("Hello World"), "hello-world")
        self.assertEqual(slugify("The  Unknown!"), "the-unknown")
        self.assertEqual(slugify("Cat & Dog"), "cat-dog")

    def test_generate_story_content(self):
        seed = {
            "sub_genre": "Slasher",
            "theme": "Isolation",
            "setting": "Remote Cabin"
        }
        content = generate_story_content(seed)

        self.assertIn("title", content)
        self.assertIn("summary", content)
        self.assertIn("story_text", content)
        self.assertIn("hooks", content)
        self.assertEqual(len(content["hooks"]), 3)
        self.assertIn("Slasher", content["summary"])
        self.assertIn("Remote Cabin", content["title"])

    def test_save_story(self):
        story_data = {
            "title": "Test Title",
            "summary": "Test Summary",
            "story_text": "Test Story Text",
            "hooks": ["Hook 1", "Hook 2", "Hook 3"],
            "seed": {"key": "value"}
        }

        filepath = save_story(story_data)

        self.assertTrue(os.path.exists(filepath))
        self.assertTrue(filepath.startswith(self.test_dir))

        with open(filepath, "r") as f:
            content = f.read()
            self.assertIn("# Test Title", content)
            self.assertIn("**Summary:** Test Summary", content)
            self.assertIn("Test Story Text", content)
            self.assertIn("Hook 1", content)
            self.assertIn("Seed Configuration:", content)

if __name__ == '__main__':
    unittest.main()
