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
            f.write("{invalid_json: true}")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        test_data = {"last_subgenre": "Cosmic Horror", "last_setting": "Space Station"}
        save_state(test_data, self.test_state_file)
        state = load_state(self.test_state_file)
        self.assertEqual(state, test_data)

    def test_generate_seed_avoids_previous(self):
        test_data = {"last_subgenre": "Cosmic Horror", "last_setting": "Space Station"}
        save_state(test_data, self.test_state_file)

        seed = generate_seed(self.test_state_file)

        self.assertNotEqual(seed["subgenre"], "Cosmic Horror")
        self.assertNotEqual(seed["setting"], "Space Station")

        # Verify state was updated
        updated_state = load_state(self.test_state_file)
        self.assertEqual(updated_state["last_subgenre"], seed["subgenre"])
        self.assertEqual(updated_state["last_setting"], seed["setting"])

if __name__ == "__main__":
    unittest.main()
