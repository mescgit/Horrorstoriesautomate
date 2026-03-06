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

    def test_load_state_missing_file(self):
        state = load_state(self.state_file_path)
        self.assertEqual(state, {})

    def test_load_state_existing_file(self):
        expected_state = {
            "sub_genre": "Cosmic Horror",
            "theme": "Isolation",
            "setting": "Abandoned Asylum"
        }
        with open(self.state_file_path, "w") as f:
            json.dump(expected_state, f)

        state = load_state(self.state_file_path)
        self.assertEqual(state, expected_state)

    def test_save_state(self):
        state_to_save = {
            "sub_genre": "Slasher",
            "theme": "Curse",
            "setting": "Remote Cabin"
        }
        save_state(state_to_save, self.state_file_path)

        self.assertTrue(os.path.exists(self.state_file_path))
        with open(self.state_file_path, "r") as f:
            loaded_state = json.load(f)
        self.assertEqual(loaded_state, state_to_save)

    def test_generate_seed_differs_from_previous(self):
        prev_state = {
            "sub_genre": "Psychological Horror",
            "theme": "Madness",
            "setting": "Deep Forest"
        }
        save_state(prev_state, self.state_file_path)

        new_state = generate_seed(self.state_file_path)

        self.assertNotEqual(new_state["sub_genre"], prev_state["sub_genre"])
        self.assertNotEqual(new_state["theme"], prev_state["theme"])
        self.assertNotEqual(new_state["setting"], prev_state["setting"])

        self.assertIn(new_state["sub_genre"], SUB_GENRES)
        self.assertIn(new_state["theme"], THEMES)
        self.assertIn(new_state["setting"], SETTINGS)

if __name__ == "__main__":
    unittest.main()
