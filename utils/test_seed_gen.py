import unittest
import json
import os
import tempfile
from utils.seed_gen import load_state, save_state, generate_seed, SUB_GENRES, THEMES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.TemporaryDirectory()
        self.state_file = os.path.join(self.test_dir.name, 'test_state.txt')

    def tearDown(self):
        self.test_dir.cleanup()

    def test_load_state_missing(self):
        state = load_state(self.state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        state = {"sub_genre": "Cosmic Horror", "theme": "Isolation", "setting": "Space Station"}
        save_state(state, self.state_file)
        loaded_state = load_state(self.state_file)
        self.assertEqual(state, loaded_state)

    def test_generate_seed_no_prev_state(self):
        seed = generate_seed(self.state_file)
        self.assertIn(seed["sub_genre"], SUB_GENRES)
        self.assertIn(seed["theme"], THEMES)
        self.assertIn(seed["setting"], SETTINGS)

        # Verify it was saved
        saved_state = load_state(self.state_file)
        self.assertEqual(seed, saved_state)

    def test_generate_seed_with_prev_state(self):
        initial_state = {
            "sub_genre": "Cosmic Horror",
            "theme": "Isolation",
            "setting": "Space Station"
        }
        save_state(initial_state, self.state_file)

        seed = generate_seed(self.state_file)

        self.assertNotEqual(seed["sub_genre"], "Cosmic Horror")
        self.assertNotEqual(seed["theme"], "Isolation")
        self.assertNotEqual(seed["setting"], "Space Station")

        self.assertIn(seed["sub_genre"], SUB_GENRES)
        self.assertIn(seed["theme"], THEMES)
        self.assertIn(seed["setting"], SETTINGS)

if __name__ == '__main__':
    unittest.main()
