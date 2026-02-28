import unittest
import os
import shutil
from utils.story_gen import create_story, slugify, generate_story_text
from utils.seed_gen import SUB_GENRES, THEMES, SETTINGS

class TestStoryGen(unittest.TestCase):
    def setUp(self):
        self.output_dir = os.path.join("content", "horror")
        os.makedirs(self.output_dir, exist_ok=True)
        # Clear out directory before tests
        for filename in os.listdir(self.output_dir):
            file_path = os.path.join(self.output_dir, filename)
            if os.path.isfile(file_path):
                os.remove(file_path)

    def tearDown(self):
        if os.path.exists(self.output_dir):
            shutil.rmtree(self.output_dir)

    def test_slugify(self):
        self.assertEqual(slugify("Hello World!"), "hello_world")
        self.assertEqual(slugify("The 13th Ghost"), "the_13th_ghost")

    def test_generate_story_text_length(self):
        seed = {
            'sub_genre': 'Cosmic Horror',
            'theme': 'Madness',
            'setting': 'Space Station'
        }
        text = generate_story_text(seed, min_words=1200)
        word_count = len(text.split())
        self.assertGreaterEqual(word_count, 1200)
        self.assertLessEqual(word_count, 2500)

    def test_create_story(self):
        filepath = create_story()
        self.assertTrue(os.path.exists(filepath))

        with open(filepath, 'r') as f:
            content = f.read()

        # Check required structure
        self.assertIn("# ", content) # Title
        self.assertIn("**Summary:**", content)
        self.assertIn("## Hooks", content)
        self.assertIn("## Story", content)

        # Check word count of the story part
        story_section = content.split("## Story")[1]
        word_count = len(story_section.split())
        self.assertGreaterEqual(word_count, 1200)
        self.assertLessEqual(word_count, 2500)

if __name__ == '__main__':
    unittest.main()
