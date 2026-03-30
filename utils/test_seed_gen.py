import unittest
import os
import tempfile
import json
from utils.seed_gen import load_state, save_state, generate_seed, SUB_GENRES, THEMES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.state_file_path = os.path.join(self.temp_dir.name, "test_state.txt")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_load_state_empty(self):
        state = load_state(self.state_file_path)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        test_state = {"theme": "Isolation", "sub_genre": "Cosmic Horror", "setting": "Space Station"}
        save_state(test_state, self.state_file_path)

        loaded_state = load_state(self.state_file_path)
        self.assertEqual(loaded_state, test_state)

    def test_generate_seed(self):
        # Generate initial seed
        seed1 = generate_seed(self.state_file_path)
        self.assertIn(seed1["sub_genre"], SUB_GENRES)
        self.assertIn(seed1["theme"], THEMES)
        self.assertIn(seed1["setting"], SETTINGS)

        # Verify it was saved
        saved_state = load_state(self.state_file_path)
        self.assertEqual(seed1, saved_state)

        # Generate second seed to test non-repetition
        seed2 = generate_seed(self.state_file_path)
        self.assertNotEqual(seed1["sub_genre"], seed2["sub_genre"])
        self.assertNotEqual(seed1["theme"], seed2["theme"])
        self.assertNotEqual(seed1["setting"], seed2["setting"])

if __name__ == '__main__':
    unittest.main()
