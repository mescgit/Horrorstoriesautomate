import unittest
import os
import json
from seed_gen import load_state, save_state, generate_seed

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
        save_state({"last_genre": "Slasher"}, self.test_state_file)
        state = load_state(self.test_state_file)
        self.assertEqual(state, {"last_genre": "Slasher"})

    def test_generate_seed_avoids_repetition(self):
        save_state({"last_genre": "Slasher", "last_setting": "Remote Cabin"}, self.test_state_file)
        genre, setting = generate_seed(self.test_state_file)
        self.assertNotEqual(genre, "Slasher")
        self.assertNotEqual(setting, "Remote Cabin")

if __name__ == "__main__":
    unittest.main()
