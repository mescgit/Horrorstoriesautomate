import json
import os
import unittest
import tempfile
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
        test_state = {"sub_genre": "Cosmic Horror", "theme": "Isolation", "setting": "Deep Forest"}
        save_state(test_state, self.state_file_path)

        loaded_state = load_state(self.state_file_path)
        self.assertEqual(loaded_state, test_state)

    def test_generate_seed_no_previous_state(self):
        seed = generate_seed(self.state_file_path)
        self.assertIn(seed["sub_genre"], SUB_GENRES)
        self.assertIn(seed["theme"], THEMES)
        self.assertIn(seed["setting"], SETTINGS)

    def test_generate_seed_with_previous_state(self):
        previous_state = {"sub_genre": "Cosmic Horror", "theme": "Isolation", "setting": "Deep Forest"}
        save_state(previous_state, self.state_file_path)

        seed = generate_seed(self.state_file_path)
        self.assertNotEqual(seed["sub_genre"], previous_state["sub_genre"])
        self.assertNotEqual(seed["theme"], previous_state["theme"])
        self.assertNotEqual(seed["setting"], previous_state["setting"])

if __name__ == "__main__":
    unittest.main()
