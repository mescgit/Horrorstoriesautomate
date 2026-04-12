import unittest
import os
import json
from utils.seed_gen import load_state, save_state, generate_seed, SUB_GENRES, THEMES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_state_file = "test_state.txt"
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def tearDown(self):
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def test_load_state_empty(self):
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        test_data = {"theme": "Isolation", "setting": "Deep Forest", "sub_genre": "Cosmic Horror"}
        save_state(test_data, self.test_state_file)
        loaded_data = load_state(self.test_state_file)
        self.assertEqual(test_data, loaded_data)

    def test_generate_seed_no_repetition(self):
        # Set a specific state
        initial_state = {
            "theme": THEMES[0],
            "setting": SETTINGS[0],
            "sub_genre": SUB_GENRES[0]
        }
        save_state(initial_state, self.test_state_file)

        # Generate new seed
        new_seed = generate_seed(self.test_state_file)

        # Ensure values are different
        self.assertNotEqual(new_seed["theme"], initial_state["theme"])
        self.assertNotEqual(new_seed["setting"], initial_state["setting"])
        self.assertNotEqual(new_seed["sub_genre"], initial_state["sub_genre"])

    def test_generate_seed_creates_file(self):
        self.assertFalse(os.path.exists(self.test_state_file))
        generate_seed(self.test_state_file)
        self.assertTrue(os.path.exists(self.test_state_file))

if __name__ == '__main__':
    unittest.main()
