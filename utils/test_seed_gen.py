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

    def test_load_state_missing(self):
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_load_state_invalid_json(self):
        with open(self.test_state_file, "w") as f:
            f.write("invalid json")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        state = {"sub_genre": "Cosmic Horror", "setting": "Deep Forest"}
        save_state(state, self.test_state_file)
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(loaded_state, state)

    def test_generate_seed(self):
        # Initial generation
        seed1 = generate_seed(self.test_state_file)
        self.assertIn(seed1["sub_genre"], SUB_GENRES)
        self.assertIn(seed1["setting"], SETTINGS)

        # Subsequent generation, should not match previous
        seed2 = generate_seed(self.test_state_file)
        self.assertNotEqual(seed1["sub_genre"], seed2["sub_genre"])
        self.assertNotEqual(seed1["setting"], seed2["setting"])

if __name__ == "__main__":
    unittest.main()
