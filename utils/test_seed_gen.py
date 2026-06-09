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
        self.assertEqual(load_state(self.test_state_file), {})

    def test_load_state_corrupted(self):
        with open(self.test_state_file, "w") as f:
            f.write("invalid json")
        self.assertEqual(load_state(self.test_state_file), {})

    def test_save_and_load_state(self):
        state = {"test": 123}
        save_state(state, self.test_state_file)
        loaded = load_state(self.test_state_file)
        self.assertEqual(loaded, state)

    def test_generate_seed_rotation(self):
        # Run 1
        sub_genre1, setting1 = generate_seed(self.test_state_file)
        self.assertEqual(sub_genre1, SUB_GENRES[0])
        self.assertEqual(setting1, SETTINGS[0])

        # Run 2
        sub_genre2, setting2 = generate_seed(self.test_state_file)
        self.assertEqual(sub_genre2, SUB_GENRES[1])
        self.assertEqual(setting2, SETTINGS[1])

if __name__ == '__main__':
    unittest.main()
