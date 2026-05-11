import unittest
import os
import json
from utils.seed_gen import load_state, save_state, generate_seed, SUBGENRES, THEMES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_state_file = "utils/test_state.txt"
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def tearDown(self):
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def test_load_state_no_file(self):
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_load_state_invalid_json(self):
        with open(self.test_state_file, "w", encoding="utf-8") as f:
            f.write("invalid json")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        test_state = {"subgenre": "Slasher", "theme": "Isolation", "setting": "Remote Cabin"}
        save_state(test_state, self.test_state_file)
        state = load_state(self.test_state_file)
        self.assertEqual(state, test_state)

    def test_generate_seed(self):
        # Initial seed
        seed1 = generate_seed(self.test_state_file)
        self.assertIn(seed1["subgenre"], SUBGENRES)
        self.assertIn(seed1["theme"], THEMES)
        self.assertIn(seed1["setting"], SETTINGS)

        # Second seed to ensure no repetition
        seed2 = generate_seed(self.test_state_file)
        self.assertNotEqual(seed1["subgenre"], seed2["subgenre"])
        self.assertNotEqual(seed1["theme"], seed2["theme"])
        self.assertNotEqual(seed1["setting"], seed2["setting"])

if __name__ == '__main__':
    unittest.main()
