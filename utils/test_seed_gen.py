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

    def test_load_state_missing(self):
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_load_state_invalid_json(self):
        with open(self.test_state_file, "w") as f:
            f.write("invalid json")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        test_state = {"theme": "Isolation", "sub_genre": "Slasher", "setting": "Remote Cabin"}
        save_state(test_state, self.test_state_file)
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(test_state, loaded_state)

    def test_generate_seed_unique_from_previous(self):
        # Set a previous state
        initial_state = {"theme": THEMES[0], "sub_genre": SUB_GENRES[0], "setting": SETTINGS[0]}
        save_state(initial_state, self.test_state_file)

        # Generate new seed
        new_seed = generate_seed(self.test_state_file)

        # Ensure they are different
        self.assertNotEqual(new_seed["theme"], initial_state["theme"])
        self.assertNotEqual(new_seed["sub_genre"], initial_state["sub_genre"])
        self.assertNotEqual(new_seed["setting"], initial_state["setting"])

    def test_generate_seed_creates_state_file(self):
        self.assertFalse(os.path.exists(self.test_state_file))
        generate_seed(self.test_state_file)
        self.assertTrue(os.path.exists(self.test_state_file))

if __name__ == "__main__":
    unittest.main()
