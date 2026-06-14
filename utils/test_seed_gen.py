import unittest
import os
import json
from seed_gen import load_state, save_state, generate_seed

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
        state = {"genre": "Cosmic Horror", "setting": "Space Station"}
        save_state(state, self.test_state_file)
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(state, loaded_state)

    def test_generate_seed_no_repetition(self):
        initial_state = {"genre": "Cosmic Horror", "setting": "Space Station"}
        save_state(initial_state, self.test_state_file)

        generate_seed(self.test_state_file)
        new_state = load_state(self.test_state_file)

        self.assertNotEqual(new_state["genre"], "Cosmic Horror")
        self.assertNotEqual(new_state["setting"], "Space Station")

if __name__ == "__main__":
    unittest.main()
