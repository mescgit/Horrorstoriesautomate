import unittest
import os
import json
from utils.seed_gen import load_state, save_state, generate_seed, THEMES, SETTINGS, SUB_GENRES

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_state_file = "utils/test_state.txt"
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def tearDown(self):
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def test_load_state_empty(self):
        self.assertEqual(load_state(self.test_state_file), {})

    def test_save_and_load_state(self):
        test_state = {"last_theme": "Isolation", "last_setting": "Remote Cabin", "last_sub_genre": "Cosmic Horror"}
        save_state(test_state, self.test_state_file)
        self.assertEqual(load_state(self.test_state_file), test_state)

    def test_load_state_invalid_json(self):
        with open(self.test_state_file, "w") as f:
            f.write("invalid json")
        self.assertEqual(load_state(self.test_state_file), {})

    def test_generate_seed_first_run(self):
        seed = generate_seed(self.test_state_file)
        self.assertIn(seed["theme"], THEMES)
        self.assertIn(seed["setting"], SETTINGS)
        self.assertIn(seed["sub_genre"], SUB_GENRES)

    def test_generate_seed_no_repetition(self):
        test_state = {
            "last_theme": THEMES[0],
            "last_setting": SETTINGS[0],
            "last_sub_genre": SUB_GENRES[0]
        }
        save_state(test_state, self.test_state_file)

        seed = generate_seed(self.test_state_file)
        self.assertNotEqual(seed["theme"], THEMES[0])
        self.assertNotEqual(seed["setting"], SETTINGS[0])
        self.assertNotEqual(seed["sub_genre"], SUB_GENRES[0])

if __name__ == '__main__':
    unittest.main()
