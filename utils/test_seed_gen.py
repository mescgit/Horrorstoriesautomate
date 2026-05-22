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

    def test_load_state_nonexistent(self):
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        test_state = {"previous_subgenres": ["Slasher"], "previous_settings": ["Remote Cabin"]}
        save_state(test_state, self.test_state_file)
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(test_state, loaded_state)

    def test_load_state_invalid_json(self):
        with open(self.test_state_file, "w") as f:
            f.write("invalid json content")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_generate_seed_creates_valid_seed(self):
        seed = generate_seed(self.test_state_file)
        self.assertIn("subgenre", seed)
        self.assertIn("setting", seed)
        self.assertIn(seed["subgenre"], SUBGENRES)
        self.assertIn(seed["setting"], SETTINGS)

    def test_generate_seed_avoids_repetition(self):
        # Force the state to contain all but one subgenre and setting
        all_but_one_subgenre = SUBGENRES[:-1]
        all_but_one_setting = SETTINGS[:-1]
        expected_subgenre = SUBGENRES[-1]
        expected_setting = SETTINGS[-1]

        state = {
            "previous_subgenres": all_but_one_subgenre,
            "previous_settings": all_but_one_setting
        }
        save_state(state, self.test_state_file)

        seed = generate_seed(self.test_state_file)
        self.assertEqual(seed["subgenre"], expected_subgenre)
        self.assertEqual(seed["setting"], expected_setting)

if __name__ == '__main__':
    unittest.main()
