import json
import os
import unittest
import tempfile
from utils.seed_gen import load_state, save_state, generate_seed, THEMES, SUB_GENRES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.TemporaryDirectory()
        self.state_file_path = os.path.join(self.test_dir.name, "state.txt")

    def tearDown(self):
        self.test_dir.cleanup()

    def test_load_state_missing(self):
        state = load_state(self.state_file_path)
        self.assertEqual(state, {})

    def test_load_state_invalid_json(self):
        with open(self.state_file_path, "w") as f:
            f.write("invalid json")
        state = load_state(self.state_file_path)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        state = {"theme": "Isolation", "sub_genre": "Cosmic Horror", "setting": "Deep Forest"}
        save_state(state, self.state_file_path)
        loaded_state = load_state(self.state_file_path)
        self.assertEqual(state, loaded_state)

    def test_generate_seed_first_run(self):
        seed = generate_seed(self.state_file_path)
        self.assertIn(seed["theme"], THEMES)
        self.assertIn(seed["sub_genre"], SUB_GENRES)
        self.assertIn(seed["setting"], SETTINGS)

    def test_generate_seed_different_from_prev(self):
        # Initial run
        seed1 = generate_seed(self.state_file_path)

        # Second run
        seed2 = generate_seed(self.state_file_path)

        self.assertNotEqual(seed1["theme"], seed2["theme"])
        self.assertNotEqual(seed1["sub_genre"], seed2["sub_genre"])
        self.assertNotEqual(seed1["setting"], seed2["setting"])

if __name__ == "__main__":
    unittest.main()
