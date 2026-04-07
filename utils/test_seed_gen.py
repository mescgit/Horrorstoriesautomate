import unittest
import os
import tempfile
import json
from utils.seed_gen import load_state, save_state, generate_seed, SUB_GENRES, THEMES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.TemporaryDirectory()
        self.state_file_path = os.path.join(self.test_dir.name, "state.txt")

    def tearDown(self):
        self.test_dir.cleanup()

    def test_load_state_missing(self):
        state = load_state(self.state_file_path)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        test_state = {"sub_genre": "Cosmic Horror", "theme": "Isolation", "setting": "Remote Cabin"}
        save_state(test_state, self.state_file_path)
        state = load_state(self.state_file_path)
        self.assertEqual(state, test_state)

    def test_generate_seed(self):
        seed = generate_seed(self.state_file_path)
        self.assertIn(seed["sub_genre"], SUB_GENRES)
        self.assertIn(seed["theme"], THEMES)
        self.assertIn(seed["setting"], SETTINGS)

        # Verify it was saved
        saved_state = load_state(self.state_file_path)
        self.assertEqual(seed, saved_state)

    def test_generate_seed_different_from_previous(self):
        initial_state = {
            "sub_genre": SUB_GENRES[0],
            "theme": THEMES[0],
            "setting": SETTINGS[0]
        }
        save_state(initial_state, self.state_file_path)

        # We might need to run this multiple times if there was only 1 choice, but there are many.
        # It's guaranteed to be different because of how random.choice is filtered.
        new_seed = generate_seed(self.state_file_path)

        self.assertNotEqual(new_seed["sub_genre"], initial_state["sub_genre"])
        self.assertNotEqual(new_seed["theme"], initial_state["theme"])
        self.assertNotEqual(new_seed["setting"], initial_state["setting"])

if __name__ == '__main__':
    unittest.main()
