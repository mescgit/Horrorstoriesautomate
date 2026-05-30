import unittest
import os
import json
from seed_gen import load_state, save_state, generate_seed

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_state_file = 'utils/test_state.txt'
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def tearDown(self):
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def test_load_state_empty(self):
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        state_to_save = {"last_genre": "Slasher", "last_setting": "High School"}
        save_state(state_to_save, self.test_state_file)
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(loaded_state, state_to_save)

    def test_load_state_corrupted(self):
        with open(self.test_state_file, 'w') as f:
            f.write("not json")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_generate_seed_no_repetition(self):
        # Force a state
        save_state({"last_genre": "Cosmic Horror", "last_setting": "Space Station"}, self.test_state_file)
        genre, setting = generate_seed(self.test_state_file)
        self.assertNotEqual(genre, "Cosmic Horror")
        self.assertNotEqual(setting, "Space Station")

if __name__ == '__main__':
    unittest.main()
