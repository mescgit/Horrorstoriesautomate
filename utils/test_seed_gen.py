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

    def test_load_state_invalid_json(self):
        with open(self.test_state_file, "w") as f:
            f.write("invalid json {")

        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_load_state_empty_file(self):
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_save_state(self):
        state = {"last_genre": "Slasher", "last_setting": "Space Station"}
        save_state(state, self.test_state_file)

        with open(self.test_state_file, "r") as f:
            loaded_state = json.load(f)

        self.assertEqual(state, loaded_state)

    def test_generate_seed_unique(self):
        # Initial state
        initial_state = {"last_genre": "Cosmic Horror", "last_setting": "Remote Cabin"}
        save_state(initial_state, self.test_state_file)

        new_state = generate_seed(self.test_state_file)

        self.assertNotEqual(new_state["last_genre"], "Cosmic Horror")
        self.assertNotEqual(new_state["last_setting"], "Remote Cabin")
        self.assertIn(new_state["last_genre"], SUB_GENRES)
        self.assertIn(new_state["last_setting"], SETTINGS)

if __name__ == '__main__':
    unittest.main()
