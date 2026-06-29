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

    def test_load_state_empty(self):
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        test_state = {"last_genre": "Slasher", "last_setting": "Remote Cabin"}
        save_state(test_state, self.test_state_file)
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(loaded_state, test_state)

    def test_generate_seed_returns_valid(self):
        genre, setting = generate_seed(self.test_state_file)
        self.assertIn(genre, SUB_GENRES)
        self.assertIn(setting, SETTINGS)

    def test_generate_seed_avoids_repeats(self):
        # Initial state
        initial_genre = "Cosmic Horror"
        initial_setting = "Space Station"
        save_state({"last_genre": initial_genre, "last_setting": initial_setting}, self.test_state_file)

        # Generate new seed
        genre, setting = generate_seed(self.test_state_file)

        # Check it didn't repeat
        self.assertNotEqual(genre, initial_genre)
        self.assertNotEqual(setting, initial_setting)

    def test_load_state_invalid_json(self):
        with open(self.test_state_file, 'w') as f:
            f.write("invalid json {")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

if __name__ == '__main__':
    unittest.main()
