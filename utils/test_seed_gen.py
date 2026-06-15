import unittest
import os
import json
from seed_gen import load_state, save_state, generate_seed, SUB_GENRES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_state_file = "utils/test_state.txt"
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def tearDown(self):
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def test_load_state_non_existent(self):
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_load_state_empty(self):
        with open(self.test_state_file, "w") as f:
            f.write("")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_load_state_invalid_json(self):
        with open(self.test_state_file, "w") as f:
            f.write("invalid json")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_load_state_valid_json(self):
        test_state = {"last_genre": "Slasher", "last_setting": "Remote Cabin"}
        with open(self.test_state_file, "w") as f:
            json.dump(test_state, f)
        state = load_state(self.test_state_file)
        self.assertEqual(state, test_state)

    def test_save_state(self):
        test_state = {"last_genre": "Cosmic Horror", "last_setting": "Space Station"}
        save_state(test_state, self.test_state_file)

        self.assertTrue(os.path.exists(self.test_state_file))
        with open(self.test_state_file, "r") as f:
            state = json.load(f)
        self.assertEqual(state, test_state)

    def test_generate_seed_first_run(self):
        genre, setting = generate_seed(self.test_state_file)
        self.assertIn(genre, SUB_GENRES)
        self.assertIn(setting, SETTINGS)

        state = load_state(self.test_state_file)
        self.assertEqual(state.get("last_genre"), genre)
        self.assertEqual(state.get("last_setting"), setting)

    def test_generate_seed_consecutive_runs(self):
        # Set initial state
        initial_state = {"last_genre": "Slasher", "last_setting": "High School"}
        save_state(initial_state, self.test_state_file)

        # Generate new seed
        genre, setting = generate_seed(self.test_state_file)

        # Should not be the same as the last ones
        self.assertNotEqual(genre, "Slasher")
        self.assertNotEqual(setting, "High School")
        self.assertIn(genre, SUB_GENRES)
        self.assertIn(setting, SETTINGS)

if __name__ == '__main__':
    unittest.main()
