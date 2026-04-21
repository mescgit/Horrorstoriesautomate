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
        test_state = {"sub_genre": "Slasher", "theme": "Isolation", "setting": "Remote Cabin"}
        save_state(test_state, self.test_state_file)
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(loaded_state, test_state)

    def test_generate_seed_creates_file(self):
        seed = generate_seed(self.test_state_file)
        self.assertTrue(os.path.exists(self.test_state_file))
        self.assertIn("sub_genre", seed)
        self.assertIn("theme", seed)
        self.assertIn("setting", seed)

    def test_generate_seed_different_from_previous(self):
        test_state = {"sub_genre": "Slasher", "theme": "Isolation", "setting": "Remote Cabin"}
        save_state(test_state, self.test_state_file)

        seed = generate_seed(self.test_state_file)
        self.assertNotEqual(seed["sub_genre"], "Slasher")
        self.assertNotEqual(seed["theme"], "Isolation")
        self.assertNotEqual(seed["setting"], "Remote Cabin")

        self.assertIn(seed["sub_genre"], SUB_GENRES)
        self.assertIn(seed["theme"], THEMES)
        self.assertIn(seed["setting"], SETTINGS)

if __name__ == "__main__":
    unittest.main()
