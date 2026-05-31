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

    def test_load_state_missing(self):
        self.assertEqual(load_state(TEST_STATE_FILE), {})

    def test_load_state_invalid_json(self):
        with open(TEST_STATE_FILE, 'w') as f:
            f.write("{invalid_json}")
        self.assertEqual(load_state(TEST_STATE_FILE), {})

    def test_save_and_load_state(self):
        state = {"recent_subgenres": ["Cosmic Horror"]}
        save_state(state, TEST_STATE_FILE)
        loaded = load_state(TEST_STATE_FILE)
        self.assertEqual(loaded, state)

    def test_generate_seed(self):
        seed = generate_seed(TEST_STATE_FILE)
        self.assertIn(seed["subgenre"], SUBGENRES)
        self.assertIn(seed["setting"], SETTINGS)

        # Verify state is updated
        state = load_state(TEST_STATE_FILE)
        self.assertIn(seed["subgenre"], state["recent_subgenres"])
        self.assertIn(seed["setting"], state["recent_settings"])

    def test_generate_seed_avoid_recent(self):
        state = {
            "recent_subgenres": SUBGENRES[:-1],
            "recent_settings": SETTINGS[:-1]
        }
        save_state(state, TEST_STATE_FILE)

        seed = generate_seed(TEST_STATE_FILE)
        self.assertEqual(seed["subgenre"], SUBGENRES[-1])
        self.assertEqual(seed["setting"], SETTINGS[-1])

if __name__ == '__main__':
    unittest.main()
