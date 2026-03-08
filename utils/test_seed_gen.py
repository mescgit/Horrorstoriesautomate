import unittest
import os
import json
import tempfile
from utils.seed_gen import load_state, save_state, generate_seed, SUB_GENRES, THEMES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.TemporaryDirectory()
        self.state_file_path = os.path.join(self.test_dir.name, "test_state.txt")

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

    def test_generate_seed(self):
        initial_state = {"sub_genre": "Slasher", "theme": "Curse", "setting": "Deep Forest"}
        save_state(initial_state, self.state_file_path)

        new_seed = generate_seed(self.state_file_path)

        self.assertIn("sub_genre", new_seed)
        self.assertIn("theme", new_seed)
        self.assertIn("setting", new_seed)

        self.assertIn(new_seed["sub_genre"], SUB_GENRES)
        self.assertIn(new_seed["theme"], THEMES)
        self.assertIn(new_seed["setting"], SETTINGS)

        self.assertNotEqual(new_seed["sub_genre"], initial_state["sub_genre"])
        self.assertNotEqual(new_seed["theme"], initial_state["theme"])
        self.assertNotEqual(new_seed["setting"], initial_state["setting"])

if __name__ == '__main__':
    unittest.main()
