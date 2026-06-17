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

    def test_load_state_invalid_json(self):
        with open(self.test_state_file, 'w') as f:
            f.write("invalid json")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        test_state = {"last_genre": "Cosmic Horror", "last_setting": "Space Station"}
        save_state(test_state, self.test_state_file)
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(loaded_state, test_state)

    def test_generate_seed_unique(self):
        # Set a state so we can check if it avoids repetition
        initial_state = {"last_genre": "Slasher", "last_setting": "Deep Forest"}
        save_state(initial_state, self.test_state_file)

        genre, setting = generate_seed(self.test_state_file)

        self.assertNotEqual(genre, "Slasher")
        self.assertNotEqual(setting, "Deep Forest")
        self.assertIn(genre, SUB_GENRES)
        self.assertIn(setting, SETTINGS)

        # Verify state is updated
        new_state = load_state(self.test_state_file)
        self.assertEqual(new_state["last_genre"], genre)
        self.assertEqual(new_state["last_setting"], setting)

if __name__ == '__main__':
    unittest.main()
