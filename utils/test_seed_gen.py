import unittest
import os
import json
from utils.seed_gen import load_state, save_state, generate_seed, SUB_GENRES, THEMES, SETTINGS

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
        test_state = {"sub_genre": "Cosmic Horror", "theme": "Isolation", "setting": "Space Station"}
        save_state(test_state, self.test_state_file)

        loaded_state = load_state(self.test_state_file)
        self.assertEqual(loaded_state, test_state)

    def test_generate_seed_no_previous_state(self):
        seed = generate_seed(self.test_state_file)
        self.assertIn(seed["sub_genre"], SUB_GENRES)
        self.assertIn(seed["theme"], THEMES)
        self.assertIn(seed["setting"], SETTINGS)

        saved_state = load_state(self.test_state_file)
        self.assertEqual(seed, saved_state)

    def test_generate_seed_with_previous_state(self):
        prev_state = {
            "sub_genre": SUB_GENRES[0],
            "theme": THEMES[0],
            "setting": SETTINGS[0]
        }
        save_state(prev_state, self.test_state_file)

        new_seed = generate_seed(self.test_state_file)

        self.assertNotEqual(new_seed["sub_genre"], prev_state["sub_genre"])
        self.assertNotEqual(new_seed["theme"], prev_state["theme"])
        self.assertNotEqual(new_seed["setting"], prev_state["setting"])

if __name__ == '__main__':
    unittest.main()
