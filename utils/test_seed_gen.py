import json
import os
import unittest
import tempfile
from utils.seed_gen import load_state, save_state, generate_seed, SUB_GENRES, THEMES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.TemporaryDirectory()
        self.state_file = os.path.join(self.test_dir.name, "state.txt")

    def tearDown(self):
        self.test_dir.cleanup()

    def test_load_state_missing_file(self):
        state = load_state(self.state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        test_state = {
            "sub_genre": "Cosmic Horror",
            "theme": "Isolation",
            "setting": "Abandoned Asylum"
        }
        save_state(test_state, self.state_file)
        loaded_state = load_state(self.state_file)
        self.assertEqual(test_state, loaded_state)

    def test_generate_seed_creates_file(self):
        seed = generate_seed(self.state_file)
        self.assertTrue(os.path.exists(self.state_file))
        self.assertIn(seed["sub_genre"], SUB_GENRES)
        self.assertIn(seed["theme"], THEMES)
        self.assertIn(seed["setting"], SETTINGS)

    def test_consecutive_seeds_differ(self):
        seed1 = generate_seed(self.state_file)
        seed2 = generate_seed(self.state_file)

        self.assertNotEqual(seed1["sub_genre"], seed2["sub_genre"])
        self.assertNotEqual(seed1["theme"], seed2["theme"])
        self.assertNotEqual(seed1["setting"], seed2["setting"])

if __name__ == "__main__":
    unittest.main()
