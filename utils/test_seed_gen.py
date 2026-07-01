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

    def test_load_state_invalid_json(self):
        with open(self.test_state_file, "w") as f:
            f.write("{invalid json}")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        state = {"last_subgenre": "Slasher", "last_setting": "Deep Forest"}
        save_state(state, self.test_state_file)
        loaded = load_state(self.test_state_file)
        self.assertEqual(loaded, state)

    def test_generate_seed_unique(self):
        state = {"last_subgenre": "Slasher", "last_setting": "Deep Forest"}
        save_state(state, self.test_state_file)

        subgenre, setting = generate_seed(self.test_state_file)

        self.assertNotEqual(subgenre, "Slasher")
        self.assertNotEqual(setting, "Deep Forest")
        self.assertIn(subgenre, SUBGENRES)
        self.assertIn(setting, SETTINGS)

        new_state = load_state(self.test_state_file)
        self.assertEqual(new_state["last_subgenre"], subgenre)
        self.assertEqual(new_state["last_setting"], setting)

if __name__ == "__main__":
    unittest.main()
