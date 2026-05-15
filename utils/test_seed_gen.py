import unittest
import os
import json
from seed_gen import load_state, save_state, generate_seed, THEMES, SUB_GENRES, SETTINGS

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
        with open(self.test_state_file, "w") as f:
            f.write("invalid json")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        state_to_save = {"theme": "Curse", "sub_genre": "Slasher", "setting": "Remote Cabin"}
        save_state(state_to_save, self.test_state_file)
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(state_to_save, loaded_state)

    def test_generate_seed_creates_new_seed(self):
        initial_state = {"theme": THEMES[0], "sub_genre": SUB_GENRES[0], "setting": SETTINGS[0]}
        save_state(initial_state, self.test_state_file)

        new_seed = generate_seed(self.test_state_file)

        self.assertNotEqual(new_seed["theme"], initial_state["theme"])
        self.assertNotEqual(new_seed["sub_genre"], initial_state["sub_genre"])
        self.assertNotEqual(new_seed["setting"], initial_state["setting"])

    def test_generate_seed_creates_valid_seed(self):
        seed = generate_seed(self.test_state_file)
        self.assertIn(seed["theme"], THEMES)
        self.assertIn(seed["sub_genre"], SUB_GENRES)
        self.assertIn(seed["setting"], SETTINGS)

if __name__ == '__main__':
    unittest.main()
