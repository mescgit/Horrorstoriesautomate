import os
import unittest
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

    def test_save_and_load_state(self):
        test_state = {"last_genre": "Cosmic Horror", "last_setting": "Deep Forest"}
        save_state(test_state, self.test_state_file)
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(test_state, loaded_state)

    def test_load_state_corrupted(self):
        with open(self.test_state_file, "w") as f:
            f.write("{invalid json")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_generate_seed_unique(self):
        test_state = {"last_genre": "Slasher", "last_setting": "Remote Cabin"}
        save_state(test_state, self.test_state_file)

        seed = generate_seed(self.test_state_file)

        self.assertNotEqual(seed["genre"], "Slasher")
        self.assertNotEqual(seed["setting"], "Remote Cabin")

        loaded_state = load_state(self.test_state_file)
        self.assertEqual(loaded_state["last_genre"], seed["genre"])
        self.assertEqual(loaded_state["last_setting"], seed["setting"])

if __name__ == "__main__":
    unittest.main()
