import json
import os
import unittest
import tempfile

from utils.seed_gen import load_state, save_state, generate_seed, SUB_GENRES, THEMES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.TemporaryDirectory()
        self.state_file_path = os.path.join(self.test_dir.name, "state.txt")

    def tearDown(self):
        self.test_dir.cleanup()

    def test_load_state_empty(self):
        state = load_state(self.state_file_path)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        test_state = {
            "sub_genre": "Cosmic Horror",
            "theme": "Isolation",
            "setting": "Abandoned Asylum"
        }
        save_state(test_state, self.state_file_path)
        loaded_state = load_state(self.state_file_path)
        self.assertEqual(test_state, loaded_state)

    def test_generate_unique_seed(self):
        # Generate initial seed
        seed1 = generate_seed(self.state_file_path)

        # Verify format
        self.assertIn("sub_genre", seed1)
        self.assertIn("theme", seed1)
        self.assertIn("setting", seed1)

        self.assertIn(seed1["sub_genre"], SUB_GENRES)
        self.assertIn(seed1["theme"], THEMES)
        self.assertIn(seed1["setting"], SETTINGS)

        # Ensure it was saved properly
        saved_state = load_state(self.state_file_path)
        self.assertEqual(seed1, saved_state)

        # Generate second seed and ensure it is different
        seed2 = generate_seed(self.state_file_path)
        self.assertNotEqual(seed1["sub_genre"], seed2["sub_genre"])
        self.assertNotEqual(seed1["theme"], seed2["theme"])
        self.assertNotEqual(seed1["setting"], seed2["setting"])

if __name__ == '__main__':
    unittest.main()
