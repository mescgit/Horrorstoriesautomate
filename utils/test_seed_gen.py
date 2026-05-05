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

    def test_load_state_invalid_json(self):
        with open(self.test_state_file, "w") as f:
            f.write("invalid json")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        test_state = {"theme": "Curse", "sub_genre": "Slasher", "setting": "Remote Cabin"}
        save_state(test_state, self.test_state_file)
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(test_state, loaded_state)

    def test_generate_seed_no_prev_state(self):
        seed = generate_seed(self.test_state_file)
        self.assertIn(seed["theme"], THEMES)
        self.assertIn(seed["sub_genre"], SUB_GENRES)
        self.assertIn(seed["setting"], SETTINGS)

        # Verify it was saved
        saved_state = load_state(self.test_state_file)
        self.assertEqual(seed, saved_state)

    def test_generate_seed_with_prev_state(self):
        prev_state = {"theme": "Isolation", "sub_genre": "Cosmic Horror", "setting": "Abandoned Asylum"}
        save_state(prev_state, self.test_state_file)

        seed = generate_seed(self.test_state_file)

        self.assertNotEqual(seed["theme"], prev_state["theme"])
        self.assertNotEqual(seed["sub_genre"], prev_state["sub_genre"])
        self.assertNotEqual(seed["setting"], prev_state["setting"])

        self.assertIn(seed["theme"], THEMES)
        self.assertIn(seed["sub_genre"], SUB_GENRES)
        self.assertIn(seed["setting"], SETTINGS)

if __name__ == "__main__":
    unittest.main()
