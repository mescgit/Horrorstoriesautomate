import unittest
import os
import json
import tempfile
from utils.seed_gen import load_state, save_state, generate_seed, SUB_GENRES, THEMES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.TemporaryDirectory()
        self.state_file_path = os.path.join(self.test_dir.name, 'state.txt')

    def tearDown(self):
        self.test_dir.cleanup()

    def test_load_state_missing(self):
        state = load_state(self.state_file_path)
        self.assertEqual(state, {})

    def test_load_state_existing(self):
        test_state = {"sub_genre": "Cosmic Horror", "theme": "Isolation", "setting": "Space Station"}
        with open(self.state_file_path, 'w') as f:
            json.dump(test_state, f)

        state = load_state(self.state_file_path)
        self.assertEqual(state, test_state)

    def test_save_state(self):
        test_state = {"sub_genre": "Slasher", "theme": "Curse", "setting": "Remote Cabin"}
        save_state(test_state, self.state_file_path)

        with open(self.state_file_path, 'r') as f:
            state = json.load(f)
        self.assertEqual(state, test_state)

    def test_generate_seed(self):
        # Generate initial seed
        seed1 = generate_seed(self.state_file_path)
        self.assertIn(seed1["sub_genre"], SUB_GENRES)
        self.assertIn(seed1["theme"], THEMES)
        self.assertIn(seed1["setting"], SETTINGS)

        # Generate next seed and ensure it differs
        seed2 = generate_seed(self.state_file_path)
        self.assertNotEqual(seed1["sub_genre"], seed2["sub_genre"])
        self.assertNotEqual(seed1["theme"], seed2["theme"])
        self.assertNotEqual(seed1["setting"], seed2["setting"])

if __name__ == '__main__':
    unittest.main()
