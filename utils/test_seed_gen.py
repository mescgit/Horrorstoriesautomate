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

    def test_load_state_not_exists(self):
        self.assertEqual(load_state(self.test_state_file), {})

    def test_save_and_load_state(self):
        state = {"last_genre": "Slasher", "last_setting": "Deep Forest"}
        save_state(state, self.test_state_file)
        self.assertEqual(load_state(self.test_state_file), state)

    def test_load_state_invalid_json(self):
        with open(self.test_state_file, "w") as f:
            f.write("invalid json")
        self.assertEqual(load_state(self.test_state_file), {})

    def test_generate_seed_no_repetition(self):
        initial_state = {"last_genre": "Cosmic Horror", "last_setting": "Space Station"}
        save_state(initial_state, self.test_state_file)

        seed = generate_seed(self.test_state_file)

        self.assertNotEqual(seed["genre"], "Cosmic Horror")
        self.assertNotEqual(seed["setting"], "Space Station")
        self.assertIn(seed["genre"], SUB_GENRES)
        self.assertIn(seed["setting"], SETTINGS)

        # Check state was updated
        new_state = load_state(self.test_state_file)
        self.assertEqual(new_state["last_genre"], seed["genre"])
        self.assertEqual(new_state["last_setting"], seed["setting"])

if __name__ == '__main__':
    unittest.main()
