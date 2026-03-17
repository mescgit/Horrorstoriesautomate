import json
import os
import tempfile
import unittest

from utils.seed_gen import load_state, save_state, generate_seed, SUB_GENRES, THEMES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.state_file = os.path.join(self.temp_dir.name, "state.txt")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_load_state_empty(self):
        state = load_state(self.state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        test_state = {"sub_genre": "Cosmic Horror", "theme": "Isolation", "setting": "Space Station"}
        save_state(test_state, self.state_file)

        loaded_state = load_state(self.state_file)
        self.assertEqual(loaded_state, test_state)

    def test_generate_seed_no_repetition(self):
        initial_state = {"sub_genre": "Cosmic Horror", "theme": "Isolation", "setting": "Space Station"}
        save_state(initial_state, self.state_file)

        new_seed = generate_seed(self.state_file)

        self.assertNotEqual(new_seed["sub_genre"], initial_state["sub_genre"])
        self.assertNotEqual(new_seed["theme"], initial_state["theme"])
        self.assertNotEqual(new_seed["setting"], initial_state["setting"])

        self.assertIn(new_seed["sub_genre"], SUB_GENRES)
        self.assertIn(new_seed["theme"], THEMES)
        self.assertIn(new_seed["setting"], SETTINGS)

        # Check if saved state updated
        saved_state = load_state(self.state_file)
        self.assertEqual(saved_state, new_seed)

if __name__ == "__main__":
    unittest.main()
