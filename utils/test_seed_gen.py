import unittest
import os
import json
from seed_gen import load_state, save_state, generate_seed, SUBGENRES, SETTINGS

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
        with open(self.test_state_file, 'w') as f:
            f.write("invalid json data")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        state = {"recent_subgenres": ["Slasher"], "recent_settings": ["Deep Forest"]}
        save_state(state, self.test_state_file)
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(state, loaded_state)

    def test_generate_seed(self):
        seed = generate_seed(self.test_state_file)
        self.assertIn(seed["subgenre"], SUBGENRES)
        self.assertIn(seed["setting"], SETTINGS)

        state = load_state(self.test_state_file)
        self.assertIn("recent_subgenres", state)
        self.assertIn("recent_settings", state)
        self.assertEqual(len(state["recent_subgenres"]), 1)
        self.assertEqual(len(state["recent_settings"]), 1)

    def test_generate_seed_rotation(self):
        # Fill state with all but one subgenre and setting
        state = {
            "recent_subgenres": SUBGENRES[:-1],
            "recent_settings": SETTINGS[:-1]
        }
        save_state(state, self.test_state_file)

        seed = generate_seed(self.test_state_file)

        # The generated seed should be the remaining one before resetting
        self.assertEqual(seed["subgenre"], SUBGENRES[-1])
        self.assertEqual(seed["setting"], SETTINGS[-1])

if __name__ == "__main__":
    unittest.main()
