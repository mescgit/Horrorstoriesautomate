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

    def test_load_state_no_file(self):
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_load_state_invalid_json(self):
        with open(self.test_state_file, 'w') as f:
            f.write("invalid json")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        state = {"last_sub_genre": "Slasher", "last_setting": "Remote Cabin"}
        save_state(state, self.test_state_file)
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(loaded_state, state)

    def test_generate_seed_unique(self):
        # Set a state to ensure it doesn't pick the same ones
        state = {"last_sub_genre": "Slasher", "last_setting": "Remote Cabin"}
        save_state(state, self.test_state_file)

        sg, s = generate_seed(self.test_state_file)

        self.assertNotEqual(sg, "Slasher")
        self.assertNotEqual(s, "Remote Cabin")
        self.assertIn(sg, SUB_GENRES)
        self.assertIn(s, SETTINGS)

        # Check that state was updated
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(loaded_state["last_sub_genre"], sg)
        self.assertEqual(loaded_state["last_setting"], s)

if __name__ == '__main__':
    unittest.main()
