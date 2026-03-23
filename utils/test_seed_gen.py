import os
import json
import unittest
from utils.seed_gen import load_state, save_state, generate_seed

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_state_file = "test_state.txt"
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def tearDown(self):
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def test_load_state_empty(self):
        # Targeting the application function `load_state` when the file is missing
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_load_state_existing(self):
        # Targeting the application function `load_state` when the file exists
        test_data = {"sub_genre": "Cosmic Horror", "theme": "Isolation", "setting": "Deep Forest"}
        with open(self.test_state_file, "w") as f:
            json.dump(test_data, f)

        state = load_state(self.test_state_file)
        self.assertEqual(state, test_data)

    def test_save_state(self):
        # Targeting the application function `save_state`
        test_data = {"sub_genre": "Slasher", "theme": "Curse", "setting": "Remote Cabin"}
        save_state(test_data, self.test_state_file)

        self.assertTrue(os.path.exists(self.test_state_file))
        with open(self.test_state_file, "r") as f:
            saved_data = json.load(f)
        self.assertEqual(saved_data, test_data)

    def test_generate_seed(self):
        # Targeting the application function `generate_seed`
        initial_state = {"sub_genre": "Cosmic Horror", "theme": "Isolation", "setting": "Deep Forest"}
        save_state(initial_state, self.test_state_file)

        new_seed = generate_seed(self.test_state_file)

        self.assertNotEqual(new_seed["sub_genre"], initial_state["sub_genre"])
        self.assertNotEqual(new_seed["theme"], initial_state["theme"])
        self.assertNotEqual(new_seed["setting"], initial_state["setting"])

        # Verify it was saved
        with open(self.test_state_file, "r") as f:
            saved_data = json.load(f)
        self.assertEqual(saved_data, new_seed)

if __name__ == "__main__":
    unittest.main()
