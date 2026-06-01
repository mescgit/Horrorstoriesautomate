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

    def test_load_state_invalid_json(self):
        with open(self.test_state_file, "w") as f:
            f.write("invalid json")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        state = {"last_genre": "Slasher", "last_setting": "Space Station"}
        save_state(state, self.test_state_file)
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(loaded_state, state)

    def test_generate_seed(self):
        genre, setting = generate_seed(self.test_state_file)
        self.assertIn(genre, GENRES)
        self.assertIn(setting, SETTINGS)

    def test_generate_seed_avoids_repetition(self):
        state = {"last_genre": "Slasher", "last_setting": "Space Station"}
        save_state(state, self.test_state_file)

        for _ in range(50):
            genre, setting = generate_seed(self.test_state_file)
            self.assertNotEqual(genre, state["last_genre"])
            self.assertNotEqual(setting, state["last_setting"])
            state = {"last_genre": genre, "last_setting": setting}

if __name__ == "__main__":
    unittest.main()
