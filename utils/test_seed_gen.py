import unittest
import os
import json
import tempfile
from utils.seed_gen import load_state, save_state, generate_seed, THEMES, SUBGENRES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.state_file_path = os.path.join(self.temp_dir.name, "state.txt")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_load_state_empty(self):
        state = load_state(self.state_file_path)
        self.assertEqual(state, {})

    def test_load_state_invalid_json(self):
        with open(self.state_file_path, "w") as f:
            f.write("invalid json")
        state = load_state(self.state_file_path)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        test_state = {"theme": "Isolation", "subgenre": "Cosmic Horror", "setting": "Remote Cabin"}
        save_state(test_state, self.state_file_path)
        state = load_state(self.state_file_path)
        self.assertEqual(state, test_state)

    def test_generate_seed(self):
        seed = generate_seed(self.state_file_path)
        self.assertIn(seed["theme"], THEMES)
        self.assertIn(seed["subgenre"], SUBGENRES)
        self.assertIn(seed["setting"], SETTINGS)

    def test_generate_seed_avoids_previous(self):
        prev_state = {"theme": "Isolation", "subgenre": "Cosmic Horror", "setting": "Remote Cabin"}
        save_state(prev_state, self.state_file_path)

        seed = generate_seed(self.state_file_path)
        self.assertNotEqual(seed["theme"], "Isolation")
        self.assertNotEqual(seed["subgenre"], "Cosmic Horror")
        self.assertNotEqual(seed["setting"], "Remote Cabin")

if __name__ == "__main__":
    unittest.main()
