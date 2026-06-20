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

    def test_load_state_corrupted(self):
        with open(self.test_state_file, 'w') as f:
            f.write("{invalid json")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        state = {"recent_genres": ["Slasher"], "recent_settings": ["Remote Cabin"]}
        save_state(state, self.test_state_file)
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(state, loaded_state)

    def test_generate_seed_format(self):
        seed = generate_seed(self.test_state_file)
        self.assertIn("sub_genre", seed)
        self.assertIn("setting", seed)
        self.assertIn(seed["sub_genre"], SUB_GENRES)
        self.assertIn(seed["setting"], SETTINGS)

    def test_generate_seed_updates_state(self):
        seed = generate_seed(self.test_state_file)
        state = load_state(self.test_state_file)
        self.assertIn("recent_genres", state)
        self.assertIn("recent_settings", state)
        self.assertEqual(state["recent_genres"][-1], seed["sub_genre"])
        self.assertEqual(state["recent_settings"][-1], seed["setting"])

    def test_generate_seed_prevents_immediate_repetition(self):
        # Force the state to have almost all genres/settings except one
        state = {
            "recent_genres": SUB_GENRES[:2],
            "recent_settings": SETTINGS[:2]
        }
        save_state(state, self.test_state_file)
        seed = generate_seed(self.test_state_file)

        # Verify it didn't pick the most recent ones
        self.assertNotIn(seed["sub_genre"], state["recent_genres"][-2:])
        self.assertNotIn(seed["setting"], state["recent_settings"][-2:])

if __name__ == '__main__':
    unittest.main()
