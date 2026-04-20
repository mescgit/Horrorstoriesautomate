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
        state = {"sub_genre": "Cosmic Horror", "theme": "Isolation", "setting": "Space Station"}
        save_state(state, self.test_state_file)
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(state, loaded_state)

    def test_generate_seed_creates_valid_keys(self):
        seed = generate_seed(self.test_state_file)
        self.assertIn("sub_genre", seed)
        self.assertIn("theme", seed)
        self.assertIn("setting", seed)

        self.assertIn(seed["sub_genre"], SUB_GENRES)
        self.assertIn(seed["theme"], THEMES)
        self.assertIn(seed["setting"], SETTINGS)

    def test_generate_seed_different_from_previous(self):
        seed1 = generate_seed(self.test_state_file)
        seed2 = generate_seed(self.test_state_file)

        self.assertNotEqual(seed1["sub_genre"], seed2["sub_genre"])
        self.assertNotEqual(seed1["theme"], seed2["theme"])
        self.assertNotEqual(seed1["setting"], seed2["setting"])

if __name__ == '__main__':
    unittest.main()
