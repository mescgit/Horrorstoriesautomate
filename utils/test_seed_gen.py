import unittest
import os
import json
from utils.seed_gen import load_state, save_state, generate_seed, THEMES, SUBGENRES, SETTINGS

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

    def test_load_state_corrupted(self):
        with open(self.test_state_file, "w") as f:
            f.write("{invalid json")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        test_state = {"last_theme": "Isolation", "last_subgenre": "Cosmic Horror", "last_setting": "Space Station"}
        save_state(test_state, self.test_state_file)
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(test_state, loaded_state)

    def test_generate_seed_creates_file(self):
        seed = generate_seed(self.test_state_file)
        self.assertTrue(os.path.exists(self.test_state_file))
        self.assertIn("last_theme", seed)
        self.assertIn("last_subgenre", seed)
        self.assertIn("last_setting", seed)

    def test_generate_seed_different_consecutive(self):
        seed1 = generate_seed(self.test_state_file)
        seed2 = generate_seed(self.test_state_file)
        self.assertNotEqual(seed1["last_theme"], seed2["last_theme"])
        self.assertNotEqual(seed1["last_subgenre"], seed2["last_subgenre"])
        self.assertNotEqual(seed1["last_setting"], seed2["last_setting"])

if __name__ == "__main__":
    unittest.main()
