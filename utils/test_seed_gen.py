import unittest
import os
import json
from seed_gen import load_state, save_state

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_state_file = "utils/test_state.txt"

    def tearDown(self):
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def test_load_state_non_existent(self):
        self.assertEqual(load_state("non_existent_file.txt"), {})

    def test_save_and_load_state(self):
        state = {"last_genre": "Cosmic Horror", "last_setting": "Abandoned Asylum"}
        save_state(state, self.test_state_file)

        loaded_state = load_state(self.test_state_file)
        self.assertEqual(loaded_state, state)

    def test_load_state_invalid_json(self):
        with open(self.test_state_file, "w") as f:
            f.write("invalid json content")

        self.assertEqual(load_state(self.test_state_file), {})

if __name__ == '__main__':
    unittest.main()
