import unittest
import os
import json
from utils.seed_gen import load_state, save_state, generate_seed, THEMES, SUB_GENRES, SETTINGS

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
        test_state = {"theme": "Isolation", "sub_genre": "Cosmic Horror", "setting": "Space Station"}
        save_state(test_state, self.test_state_file)
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(loaded_state, test_state)

    def test_generate_seed(self):
        seed = generate_seed(self.test_state_file)
        self.assertIn(seed["theme"], THEMES)
        self.assertIn(seed["sub_genre"], SUB_GENRES)
        self.assertIn(seed["setting"], SETTINGS)

    def test_generate_seed_unique(self):
        seed1 = generate_seed(self.test_state_file)
        seed2 = generate_seed(self.test_state_file)
        self.assertNotEqual(seed1["theme"], seed2["theme"])
        self.assertNotEqual(seed1["sub_genre"], seed2["sub_genre"])
        self.assertNotEqual(seed1["setting"], seed2["setting"])

    def test_load_state_invalid_json(self):
        with open(self.test_state_file, "w") as f:
            f.write("invalid json")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

if __name__ == '__main__':
    unittest.main()
