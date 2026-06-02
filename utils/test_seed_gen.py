import json
import os
import unittest
from seed_gen import load_state, save_state, generate_seed, SUB_GENRES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_state_file = "utils/test_state.txt"
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def tearDown(self):
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def test_load_state_no_file(self):
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_load_state_invalid_json(self):
        with open(self.test_state_file, "w") as f:
            f.write("invalid json")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_save_state(self):
        state = {"last_genre": "Cosmic Horror", "last_setting": "Space Station"}
        save_state(state, self.test_state_file)
        self.assertTrue(os.path.exists(self.test_state_file))
        with open(self.test_state_file, "r") as f:
            loaded_state = json.load(f)
        self.assertEqual(state, loaded_state)

    def test_generate_seed_first_run(self):
        state = generate_seed(self.test_state_file)
        self.assertIn("last_genre", state)
        self.assertIn("last_setting", state)
        self.assertIn(state["last_genre"], SUB_GENRES)
        self.assertIn(state["last_setting"], SETTINGS)

    def test_generate_seed_prevents_repetition(self):
        initial_state = {"last_genre": "Cosmic Horror", "last_setting": "Space Station"}
        save_state(initial_state, self.test_state_file)

        new_state = generate_seed(self.test_state_file)
        self.assertNotEqual(new_state["last_genre"], "Cosmic Horror")
        self.assertNotEqual(new_state["last_setting"], "Space Station")

if __name__ == "__main__":
    unittest.main()
