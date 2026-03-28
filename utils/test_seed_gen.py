import unittest
import os
import json
import tempfile
from utils.seed_gen import load_state, save_state, generate_seed, SUB_GENRES, THEMES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.TemporaryDirectory()
        self.state_file_path = os.path.join(self.test_dir.name, "state.txt")

    def tearDown(self):
        self.test_dir.cleanup()

    def test_load_state_empty(self):
        state = load_state(self.state_file_path)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        test_state = {"sub_genre": "Cosmic Horror", "theme": "Isolation", "setting": "Remote Cabin"}
        save_state(test_state, self.state_file_path)

        loaded_state = load_state(self.state_file_path)
        self.assertEqual(loaded_state, test_state)

    def test_generate_seed_first_run(self):
        seed = generate_seed(self.state_file_path)
        self.assertIn(seed["sub_genre"], SUB_GENRES)
        self.assertIn(seed["theme"], THEMES)
        self.assertIn(seed["setting"], SETTINGS)

    def test_generate_seed_avoid_repetition(self):
        initial_state = {"sub_genre": "Cosmic Horror", "theme": "Isolation", "setting": "Remote Cabin"}
        save_state(initial_state, self.state_file_path)

        new_seed = generate_seed(self.state_file_path)

        self.assertNotEqual(new_seed["sub_genre"], initial_state["sub_genre"])
        self.assertNotEqual(new_seed["theme"], initial_state["theme"])
        self.assertNotEqual(new_seed["setting"], initial_state["setting"])

        self.assertIn(new_seed["sub_genre"], SUB_GENRES)
        self.assertIn(new_seed["theme"], THEMES)
        self.assertIn(new_seed["setting"], SETTINGS)

if __name__ == '__main__':
    unittest.main()
