import unittest
import os
import tempfile
import json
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
        test_state = {"sub_genre": "Cosmic Horror", "theme": "Isolation", "setting": "Remote Cabin"}
        save_state(test_state, self.state_file)

        loaded_state = load_state(self.state_file)
        self.assertEqual(loaded_state, test_state)

    def test_generate_seed_first_run(self):
        seed = generate_seed(self.state_file)
        self.assertIn("sub_genre", seed)
        self.assertIn("theme", seed)
        self.assertIn("setting", seed)
        self.assertIn(seed["sub_genre"], SUB_GENRES)
        self.assertIn(seed["theme"], THEMES)
        self.assertIn(seed["setting"], SETTINGS)

    def test_generate_seed_prevents_repetition(self):
        test_state = {"sub_genre": "Cosmic Horror", "theme": "Isolation", "setting": "Remote Cabin"}
        save_state(test_state, self.state_file)

        seed = generate_seed(self.state_file)

        self.assertNotEqual(seed["sub_genre"], "Cosmic Horror")
        self.assertNotEqual(seed["theme"], "Isolation")
        self.assertNotEqual(seed["setting"], "Remote Cabin")

if __name__ == "__main__":
    unittest.main()
