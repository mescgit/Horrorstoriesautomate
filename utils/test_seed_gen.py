import json
import os
import unittest
import tempfile
from seed_gen import load_state, save_state, generate_seed, SUB_GENRES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.TemporaryDirectory()
        self.state_file_path = os.path.join(self.test_dir.name, "state.txt")

    def tearDown(self):
        self.test_dir.cleanup()

    def test_load_state_not_exists(self):
        state = load_state(self.state_file_path)
        self.assertEqual(state, {})

    def test_load_state_invalid_json(self):
        with open(self.state_file_path, "w") as f:
            f.write("invalid json")
        state = load_state(self.state_file_path)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        test_state = {"last_genre": "Cosmic Horror", "last_setting": "Space Station"}
        save_state(test_state, self.state_file_path)
        loaded_state = load_state(self.state_file_path)
        self.assertEqual(loaded_state, test_state)

    def test_generate_seed_first_run(self):
        genre, setting = generate_seed(self.state_file_path)
        self.assertIn(genre, SUB_GENRES)
        self.assertIn(setting, SETTINGS)

        state = load_state(self.state_file_path)
        self.assertEqual(state.get("last_genre"), genre)
        self.assertEqual(state.get("last_setting"), setting)

    def test_generate_seed_avoid_repetition(self):
        # Set a state so it avoids them
        initial_state = {"last_genre": "Slasher", "last_setting": "Remote Cabin"}
        save_state(initial_state, self.state_file_path)

        genre, setting = generate_seed(self.state_file_path)
        self.assertNotEqual(genre, "Slasher")
        self.assertNotEqual(setting, "Remote Cabin")
        self.assertIn(genre, SUB_GENRES)
        self.assertIn(setting, SETTINGS)

if __name__ == "__main__":
    unittest.main()
