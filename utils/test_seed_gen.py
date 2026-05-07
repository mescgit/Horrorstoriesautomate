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

    def test_load_state_missing(self):
        state = load_state("non_existent_file.txt")
        self.assertEqual(state, {})

    def test_load_state_corrupt(self):
        with open(self.test_state_file, "w") as f:
            f.write("invalid json")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        state = {"sub_genre": "Cosmic Horror", "theme": "Isolation", "setting": "Deep Forest"}
        save_state(state, self.test_state_file)
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(state, loaded_state)

    def test_generate_seed_uniqueness(self):
        initial_state = {"sub_genre": "Cosmic Horror", "theme": "Isolation", "setting": "Deep Forest"}
        save_state(initial_state, self.test_state_file)

        new_state = generate_seed(self.test_state_file)

        self.assertNotEqual(new_state["sub_genre"], initial_state["sub_genre"])
        self.assertNotEqual(new_state["theme"], initial_state["theme"])
        self.assertNotEqual(new_state["setting"], initial_state["setting"])

        self.assertIn(new_state["sub_genre"], SUB_GENRES)
        self.assertIn(new_state["theme"], THEMES)
        self.assertIn(new_state["setting"], SETTINGS)

if __name__ == "__main__":
    unittest.main()
