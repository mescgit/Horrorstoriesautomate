import unittest
import os
import json
from seed_gen import load_state, save_state, generate_seed, SUB_GENRES, SETTINGS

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

    def test_load_state_existing(self):
        test_data = {"last_genre": "Slasher", "last_setting": "Remote Cabin"}
        with open(self.test_state_file, "w") as f:
            json.dump(test_data, f)
        state = load_state(self.test_state_file)
        self.assertEqual(state, test_data)

    def test_load_state_corrupted(self):
        with open(self.test_state_file, "w") as f:
            f.write("invalid json")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_save_state(self):
        test_data = {"last_genre": "Folk Horror", "last_setting": "Small Village"}
        save_state(test_data, self.test_state_file)
        with open(self.test_state_file, "r") as f:
            saved_data = json.load(f)
        self.assertEqual(saved_data, test_data)

    def test_generate_seed_unique(self):
        # Force a specific state
        initial_state = {"last_genre": SUB_GENRES[0], "last_setting": SETTINGS[0]}
        save_state(initial_state, self.test_state_file)

        seed = generate_seed(self.test_state_file)

        self.assertNotEqual(seed["sub_genre"], SUB_GENRES[0])
        self.assertNotEqual(seed["setting"], SETTINGS[0])
        self.assertIn(seed["sub_genre"], SUB_GENRES)
        self.assertIn(seed["setting"], SETTINGS)

        # Check if state was updated
        new_state = load_state(self.test_state_file)
        self.assertEqual(new_state["last_genre"], seed["sub_genre"])
        self.assertEqual(new_state["last_setting"], seed["setting"])

if __name__ == "__main__":
    unittest.main()
