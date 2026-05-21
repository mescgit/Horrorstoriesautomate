import unittest
import os
import json
from utils.seed_gen import load_state, save_state, generate_seed, SUB_GENRES, SETTINGS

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
        state = {"recent_sub_genres": ["Slasher"], "recent_settings": ["Remote Cabin"]}
        save_state(state, self.test_state_file)
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(state, loaded_state)

    def test_load_state_invalid_json(self):
        with open(self.test_state_file, "w") as f:
            f.write("invalid json")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_generate_seed(self):
        sub_genre, setting = generate_seed(self.test_state_file)
        self.assertIn(sub_genre, SUB_GENRES)
        self.assertIn(setting, SETTINGS)

        state = load_state(self.test_state_file)
        self.assertIn(sub_genre, state["recent_sub_genres"])
        self.assertIn(setting, state["recent_settings"])

    def test_generate_seed_avoid_recent(self):
        state = {
            "recent_sub_genres": SUB_GENRES[:-1],
            "recent_settings": SETTINGS[:-1]
        }
        save_state(state, self.test_state_file)

        sub_genre, setting = generate_seed(self.test_state_file)
        self.assertEqual(sub_genre, SUB_GENRES[-1])
        self.assertEqual(setting, SETTINGS[-1])

if __name__ == "__main__":
    unittest.main()
