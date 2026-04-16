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
        self.assertEqual(load_state(self.test_state_file), {})

    def test_save_and_load_state(self):
        state = {"sub_genre": "Slasher", "theme": "Isolation", "setting": "Remote Cabin"}
        save_state(state, self.test_state_file)
        self.assertEqual(load_state(self.test_state_file), state)

    def test_generate_seed(self):
        # Initial run
        seed1 = generate_seed(self.test_state_file)
        self.assertIn(seed1["sub_genre"], SUB_GENRES)
        self.assertIn(seed1["theme"], THEMES)
        self.assertIn(seed1["setting"], SETTINGS)

        # Second run should differ
        seed2 = generate_seed(self.test_state_file)
        self.assertNotEqual(seed1["sub_genre"], seed2["sub_genre"])
        self.assertNotEqual(seed1["theme"], seed2["theme"])
        self.assertNotEqual(seed1["setting"], seed2["setting"])

if __name__ == '__main__':
    unittest.main()
