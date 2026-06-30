import unittest
import os
import json
from seed_gen import load_state, save_state, generate_seed, SUBGENRES, SETTINGS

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

    def test_load_state_valid_json(self):
        with open(self.test_state_file, "w") as f:
            json.dump({"last_genre": "Slasher"}, f)
        state = load_state(self.test_state_file)
        self.assertEqual(state, {"last_genre": "Slasher"})

    def test_save_state(self):
        save_state({"last_genre": "Cosmic Horror"}, self.test_state_file)
        with open(self.test_state_file, "r") as f:
            state = json.load(f)
        self.assertEqual(state, {"last_genre": "Cosmic Horror"})

    def test_generate_seed_unique_from_last(self):
        with open(self.test_state_file, "w") as f:
            json.dump({"last_genre": "Slasher", "last_setting": "Remote Cabin"}, f)

        seed = generate_seed(self.test_state_file)

        self.assertNotEqual(seed["genre"], "Slasher")
        self.assertNotEqual(seed["setting"], "Remote Cabin")
        self.assertIn(seed["genre"], SUBGENRES)
        self.assertIn(seed["setting"], SETTINGS)

        # Verify state was saved
        state = load_state(self.test_state_file)
        self.assertEqual(state["last_genre"], seed["genre"])
        self.assertEqual(state["last_setting"], seed["setting"])

if __name__ == '__main__':
    unittest.main()
