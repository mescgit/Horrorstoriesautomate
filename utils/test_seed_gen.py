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

    def test_load_state(self):
        state = load_state(self.state_file_path)
        self.assertEqual(state, {})

        state_data = {"sub_genre": "Cosmic Horror", "theme": "Isolation", "setting": "Deep Forest"}
        with open(self.state_file_path, 'w') as f:
            json.dump(state_data, f)

        state = load_state(self.state_file_path)
        self.assertEqual(state, state_data)

    def test_save_state(self):
        state_data = {"sub_genre": "Slasher", "theme": "Madness", "setting": "Abandoned Asylum"}
        save_state(state_data, self.state_file_path)

        with open(self.state_file_path, 'r') as f:
            saved_state = json.load(f)
        self.assertEqual(saved_state, state_data)

    def test_generate_seed(self):
        # Generate first seed
        seed1 = generate_seed(self.state_file_path)
        self.assertIn(seed1["sub_genre"], SUB_GENRES)
        self.assertIn(seed1["theme"], THEMES)
        self.assertIn(seed1["setting"], SETTINGS)

        # Generate second seed
        seed2 = generate_seed(self.state_file_path)
        self.assertIn(seed2["sub_genre"], SUB_GENRES)
        self.assertIn(seed2["theme"], THEMES)
        self.assertIn(seed2["setting"], SETTINGS)

        # Ensure that consecutive seeds are different in all categories
        self.assertNotEqual(seed1["sub_genre"], seed2["sub_genre"])
        self.assertNotEqual(seed1["theme"], seed2["theme"])
        self.assertNotEqual(seed1["setting"], seed2["setting"])

if __name__ == '__main__':
    unittest.main()
