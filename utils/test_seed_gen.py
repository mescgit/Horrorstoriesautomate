import unittest
import os
import json
from seed_gen import load_state, save_state, generate_seed, GENRES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_state_path = "utils/test_state.txt"
        if os.path.exists(self.test_state_path):
            os.remove(self.test_state_path)

    def tearDown(self):
        if os.path.exists(self.test_state_path):
            os.remove(self.test_state_path)

    def test_load_state_non_existent(self):
        state = load_state(self.test_state_path)
        self.assertEqual(state, {})

    def test_load_state_invalid_json(self):
        with open(self.test_state_path, "w") as f:
            f.write("invalid json")
        state = load_state(self.test_state_path)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        state = {"last_genre": "Slasher", "last_setting": "Deep Forest"}
        save_state(state, self.test_state_path)
        loaded_state = load_state(self.test_state_path)
        self.assertEqual(state, loaded_state)

    def test_generate_seed_avoids_repetition(self):
        # Force a state
        initial_state = {"last_genre": "Cosmic Horror", "last_setting": "Space Station"}
        save_state(initial_state, self.test_state_path)

        # Generate new seed
        seed = generate_seed(self.test_state_path)

        self.assertNotEqual(seed["genre"], "Cosmic Horror")
        self.assertNotEqual(seed["setting"], "Space Station")
        self.assertIn(seed["genre"], GENRES)
        self.assertIn(seed["setting"], SETTINGS)

        # Verify state is updated
        new_state = load_state(self.test_state_path)
        self.assertEqual(new_state["last_genre"], seed["genre"])
        self.assertEqual(new_state["last_setting"], seed["setting"])

if __name__ == '__main__':
    unittest.main()
