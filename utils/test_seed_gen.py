import json
import os
import unittest
import tempfile
from utils.seed_gen import load_state, save_state, generate_seed, THEMES, SUB_GENRES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.TemporaryDirectory()
        self.state_file_path = os.path.join(self.test_dir.name, "state.txt")

    def tearDown(self):
        self.test_dir.cleanup()

    def test_load_state_missing_file(self):
        state = load_state(self.state_file_path)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        state = {
            "theme": "Isolation",
            "sub_genre": "Cosmic Horror",
            "setting": "Abandoned Asylum",
        }
        save_state(state, self.state_file_path)
        loaded_state = load_state(self.state_file_path)
        self.assertEqual(loaded_state, state)

    def test_generate_seed_no_prev_state(self):
        seed = generate_seed(self.state_file_path)
        self.assertIn(seed["theme"], THEMES)
        self.assertIn(seed["sub_genre"], SUB_GENRES)
        self.assertIn(seed["setting"], SETTINGS)

    def test_generate_seed_different_from_prev(self):
        state = {
            "theme": "Isolation",
            "sub_genre": "Cosmic Horror",
            "setting": "Abandoned Asylum",
        }
        save_state(state, self.state_file_path)

        seed = generate_seed(self.state_file_path)

        self.assertNotEqual(seed["theme"], state["theme"])
        self.assertNotEqual(seed["sub_genre"], state["sub_genre"])
        self.assertNotEqual(seed["setting"], state["setting"])

        self.assertIn(seed["theme"], THEMES)
        self.assertIn(seed["sub_genre"], SUB_GENRES)
        self.assertIn(seed["setting"], SETTINGS)

if __name__ == "__main__":
    unittest.main()
