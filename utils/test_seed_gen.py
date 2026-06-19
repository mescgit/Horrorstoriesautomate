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

    def test_load_state_empty_or_missing(self):
        # Missing file
        self.assertEqual(load_state(self.test_state_file), {})

        # Empty/invalid json
        with open(self.test_state_file, "w") as f:
            f.write("invalid json")
        self.assertEqual(load_state(self.test_state_file), {})

    def test_save_and_load_state(self):
        state = {"sub_genre_idx": 1, "setting_idx": 2}
        save_state(state, self.test_state_file)
        loaded = load_state(self.test_state_file)
        self.assertEqual(loaded, state)

    def test_generate_seed_rotation(self):
        # First call
        sg1, set1 = generate_seed(self.test_state_file)
        self.assertEqual(sg1, SUB_GENRES[0])
        self.assertEqual(set1, SETTINGS[0])

        # Second call
        sg2, set2 = generate_seed(self.test_state_file)
        self.assertEqual(sg2, SUB_GENRES[1])
        self.assertEqual(set2, SETTINGS[1])

        # Verify state is updated
        state = load_state(self.test_state_file)
        self.assertEqual(state["sub_genre_idx"], 2)
        self.assertEqual(state["setting_idx"], 2)

    def test_generate_seed_wraparound(self):
        state = {
            "sub_genre_idx": len(SUB_GENRES) - 1,
            "setting_idx": len(SETTINGS) - 1
        }
        save_state(state, self.test_state_file)

        sg, setting = generate_seed(self.test_state_file)
        self.assertEqual(sg, SUB_GENRES[-1])
        self.assertEqual(setting, SETTINGS[-1])

        # Verify wraparound
        new_state = load_state(self.test_state_file)
        self.assertEqual(new_state["sub_genre_idx"], 0)
        self.assertEqual(new_state["setting_idx"], 0)

if __name__ == "__main__":
    unittest.main()
