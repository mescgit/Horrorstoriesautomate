import unittest
import os
import json
import tempfile
from utils.seed_gen import load_state, save_state, generate_seed, SUB_GENRES, THEMES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.TemporaryDirectory()
        self.state_file_path = os.path.join(self.test_dir.name, 'state.txt')

    def tearDown(self):
        self.test_dir.cleanup()

    def test_load_state_missing_file(self):
        state = load_state(self.state_file_path)
        self.assertEqual(state, {})

    def test_load_state_invalid_json(self):
        with open(self.state_file_path, 'w') as f:
            f.write("invalid json")
        state = load_state(self.state_file_path)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        test_state = {"sub_genre": "Slasher", "theme": "Isolation", "setting": "Remote Cabin"}
        save_state(test_state, self.state_file_path)
        loaded_state = load_state(self.state_file_path)
        self.assertEqual(loaded_state, test_state)

    def test_generate_seed_differs_from_previous(self):
        prev_state = {
            "sub_genre": "Cosmic Horror",
            "theme": "The Unknown",
            "setting": "Space Station"
        }
        save_state(prev_state, self.state_file_path)

        new_seed = generate_seed(self.state_file_path)

        self.assertNotEqual(new_seed["sub_genre"], prev_state["sub_genre"])
        self.assertNotEqual(new_seed["theme"], prev_state["theme"])
        self.assertNotEqual(new_seed["setting"], prev_state["setting"])

        self.assertIn(new_seed["sub_genre"], SUB_GENRES)
        self.assertIn(new_seed["theme"], THEMES)
        self.assertIn(new_seed["setting"], SETTINGS)

    def test_generate_seed_no_previous_state(self):
        new_seed = generate_seed(self.state_file_path)

        self.assertIn(new_seed["sub_genre"], SUB_GENRES)
        self.assertIn(new_seed["theme"], THEMES)
        self.assertIn(new_seed["setting"], SETTINGS)

if __name__ == '__main__':
    unittest.main()
