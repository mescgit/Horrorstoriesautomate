import unittest
import os
import json
from seed_gen import load_state, save_state, generate_seed, GENRES, SETTINGS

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
        state = {"last_genre": "Cosmic Horror", "last_setting": "Space Station"}
        save_state(state, self.test_state_file)
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(state, loaded_state)

    def test_load_state_invalid_json(self):
        with open(self.test_state_file, "w") as f:
            f.write("{invalid json")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_generate_seed_returns_valid_options(self):
        genre, setting = generate_seed(self.test_state_file)
        self.assertIn(genre, GENRES)
        self.assertIn(setting, SETTINGS)

    def test_generate_seed_no_consecutive_duplicates(self):
        state = {"last_genre": "Cosmic Horror", "last_setting": "Space Station"}
        save_state(state, self.test_state_file)
        genre, setting = generate_seed(self.test_state_file)
        self.assertNotEqual(genre, "Cosmic Horror")
        self.assertNotEqual(setting, "Space Station")

if __name__ == '__main__':
    unittest.main()
