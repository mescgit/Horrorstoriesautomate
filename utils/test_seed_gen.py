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

    def test_save_and_load_state(self):
        state = {"last_genre": "Cosmic Horror", "last_setting": "Space Station"}
        save_state(state, self.test_state_file)
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(loaded_state, state)

    def test_load_state_corrupted_json(self):
        with open(self.test_state_file, "w") as f:
            f.write("invalid json")
        self.assertEqual(load_state(self.test_state_file), {})

    def test_generate_seed(self):
        genre, setting = generate_seed(self.test_state_file)
        self.assertIn(genre, SUB_GENRES)
        self.assertIn(setting, SETTINGS)

        state = load_state(self.test_state_file)
        self.assertEqual(state["last_genre"], genre)
        self.assertEqual(state["last_setting"], setting)

    def test_generate_seed_no_repetition(self):
        genre1, setting1 = generate_seed(self.test_state_file)
        genre2, setting2 = generate_seed(self.test_state_file)

        self.assertNotEqual(genre1, genre2)
        self.assertNotEqual(setting1, setting2)

if __name__ == '__main__':
    unittest.main()
