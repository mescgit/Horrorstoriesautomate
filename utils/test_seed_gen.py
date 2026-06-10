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
        test_state = {"last_genre": "Cosmic Horror", "last_setting": "Space Station"}
        save_state(test_state, self.test_state_file)
        state = load_state(self.test_state_file)
        self.assertEqual(state, test_state)

    def test_generate_seed_unique(self):
        test_state = {"last_genre": "Cosmic Horror", "last_setting": "Space Station"}
        save_state(test_state, self.test_state_file)

        genre, setting = generate_seed(self.test_state_file)

        self.assertNotEqual(genre, "Cosmic Horror")
        self.assertNotEqual(setting, "Space Station")
        self.assertIn(genre, SUB_GENRES)
        self.assertIn(setting, SETTINGS)

        # Verify state was saved
        new_state = load_state(self.test_state_file)
        self.assertEqual(new_state["last_genre"], genre)
        self.assertEqual(new_state["last_setting"], setting)

if __name__ == "__main__":
    unittest.main()