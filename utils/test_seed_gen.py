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

    def test_load_state_nonexistent(self):
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_load_state_invalid_json(self):
        with open(self.test_state_file, "w") as f:
            f.write("invalid json")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        state = {"last_sub_genre": "Cosmic Horror", "last_setting": "Remote Cabin"}
        save_state(state, self.test_state_file)
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(state, loaded_state)

    def test_generate_seed_first_run(self):
        seed = generate_seed(self.test_state_file)
        self.assertIn("sub_genre", seed)
        self.assertIn("setting", seed)
        state = load_state(self.test_state_file)
        self.assertEqual(state["last_sub_genre"], seed["sub_genre"])
        self.assertEqual(state["last_setting"], seed["setting"])

    def test_generate_seed_prevents_repetition(self):
        state = {"last_sub_genre": "Cosmic Horror", "last_setting": "Remote Cabin"}
        save_state(state, self.test_state_file)

        # Test multiple times to ensure randomness doesn't hit the same
        for _ in range(50):
            seed = generate_seed(self.test_state_file)
            self.assertNotEqual(seed["sub_genre"], "Cosmic Horror")
            self.assertNotEqual(seed["setting"], "Remote Cabin")

            # Reset state
            save_state(state, self.test_state_file)

if __name__ == '__main__':
    unittest.main()
