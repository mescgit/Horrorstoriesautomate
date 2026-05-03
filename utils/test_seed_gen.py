import unittest
import os
import json
from utils.seed_gen import load_state, save_state, generate_seed, SUB_GENRES, THEMES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_state_file = "utils/test_state.txt"
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def tearDown(self):
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def test_load_state_missing_file(self):
        state = load_state("utils/non_existent_state.txt")
        self.assertEqual(state, {})

    def test_load_state_invalid_json(self):
        with open(self.test_state_file, "w", encoding="utf-8") as f:
            f.write("invalid json data")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        test_data = {"sub_genre": "Slasher", "theme": "Curse", "setting": "Remote Cabin"}
        save_state(test_data, self.test_state_file)
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(test_data, loaded_state)

    def test_generate_seed_creates_file(self):
        self.assertFalse(os.path.exists(self.test_state_file))
        seed = generate_seed(self.test_state_file)
        self.assertTrue(os.path.exists(self.test_state_file))

        self.assertIn(seed["sub_genre"], SUB_GENRES)
        self.assertIn(seed["theme"], THEMES)
        self.assertIn(seed["setting"], SETTINGS)

    def test_generate_seed_differs_from_previous(self):
        initial_state = {"sub_genre": "Cosmic Horror", "theme": "Isolation", "setting": "Space Station"}
        save_state(initial_state, self.test_state_file)

        new_seed = generate_seed(self.test_state_file)

        self.assertNotEqual(new_seed["sub_genre"], initial_state["sub_genre"])
        self.assertNotEqual(new_seed["theme"], initial_state["theme"])
        self.assertNotEqual(new_seed["setting"], initial_state["setting"])

if __name__ == "__main__":
    unittest.main()
