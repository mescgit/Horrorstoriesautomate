import unittest
import os
import json
from seed_gen import load_state, save_state, generate_seed, SUBGENRES, SETTINGS

TEST_STATE_FILE = "utils/test_state.txt"

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        if os.path.exists(TEST_STATE_FILE):
            os.remove(TEST_STATE_FILE)

    def tearDown(self):
        if os.path.exists(TEST_STATE_FILE):
            os.remove(TEST_STATE_FILE)

    def test_load_state_empty(self):
        state = load_state(TEST_STATE_FILE)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        test_state = {"last_subgenre": "Slasher", "last_setting": "Remote Cabin"}
        save_state(test_state, TEST_STATE_FILE)

        loaded_state = load_state(TEST_STATE_FILE)
        self.assertEqual(loaded_state, test_state)

    def test_load_state_corrupted(self):
        with open(TEST_STATE_FILE, "w") as f:
            f.write("invalid json")

        state = load_state(TEST_STATE_FILE)
        self.assertEqual(state, {})

    def test_generate_seed_first_run(self):
        seed = generate_seed(TEST_STATE_FILE)
        self.assertIn(seed["subgenre"], SUBGENRES)
        self.assertIn(seed["setting"], SETTINGS)

        state = load_state(TEST_STATE_FILE)
        self.assertEqual(state["last_subgenre"], seed["subgenre"])
        self.assertEqual(state["last_setting"], seed["setting"])

    def test_generate_seed_consecutive_runs_differ(self):
        seed1 = generate_seed(TEST_STATE_FILE)
        seed2 = generate_seed(TEST_STATE_FILE)

        self.assertNotEqual(seed1["subgenre"], seed2["subgenre"])
        self.assertNotEqual(seed1["setting"], seed2["setting"])

if __name__ == '__main__':
    unittest.main()
