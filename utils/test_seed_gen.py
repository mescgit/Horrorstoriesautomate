import unittest
import os
from seed_gen import load_state, save_state, generate_seed, GENRES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_state_path = "utils/test_state.txt"
        if os.path.exists(self.test_state_path):
            os.remove(self.test_state_path)

    def tearDown(self):
        if os.path.exists(self.test_state_path):
            os.remove(self.test_state_path)

    def test_load_state_empty(self):
        state = load_state(self.test_state_path)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        test_state = {"last_genre": "Slasher", "last_setting": "Deep Forest"}
        save_state(test_state, self.test_state_path)
        state = load_state(self.test_state_path)
        self.assertEqual(state, test_state)

    def test_generate_seed_no_repetition(self):
        test_state = {"last_genre": "Slasher", "last_setting": "Deep Forest"}
        save_state(test_state, self.test_state_path)

        seed = generate_seed(self.test_state_path)
        self.assertNotEqual(seed["genre"], "Slasher")
        self.assertNotEqual(seed["setting"], "Deep Forest")
        self.assertIn(seed["genre"], GENRES)
        self.assertIn(seed["setting"], SETTINGS)

    def test_invalid_json_state(self):
        with open(self.test_state_path, "w") as f:
            f.write("invalid json content")

        state = load_state(self.test_state_path)
        self.assertEqual(state, {})

if __name__ == '__main__':
    unittest.main()