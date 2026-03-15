import json
import os
import unittest
import tempfile

from utils.seed_gen import load_state, save_state, generate_seed, SUB_GENRES, THEMES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        # Create a temporary file for state
        self.fd, self.state_file_path = tempfile.mkstemp()

    def tearDown(self):
        # Remove the temporary file
        os.close(self.fd)
        if os.path.exists(self.state_file_path):
            os.remove(self.state_file_path)

    def test_load_state(self):
        # Test loading from a non-existent file
        os.remove(self.state_file_path)
        self.assertEqual(load_state(self.state_file_path), {})

        # Test loading an empty file (invalid json)
        with open(self.state_file_path, 'w') as f:
            f.write('')
        self.assertEqual(load_state(self.state_file_path), {})

        # Test loading valid json
        state = {"sub_genre": "Slasher", "theme": "Curse", "setting": "Remote Cabin"}
        with open(self.state_file_path, 'w') as f:
            json.dump(state, f)
        self.assertEqual(load_state(self.state_file_path), state)

    def test_save_state(self):
        state = {"sub_genre": "Cosmic Horror", "theme": "Isolation", "setting": "Abandoned Asylum"}
        save_state(state, self.state_file_path)

        with open(self.state_file_path, 'r') as f:
            loaded_state = json.load(f)

        self.assertEqual(loaded_state, state)

    def test_generate_seed(self):
        # Test generating a seed
        seed1 = generate_seed(self.state_file_path)
        self.assertIn("sub_genre", seed1)
        self.assertIn("theme", seed1)
        self.assertIn("setting", seed1)

        self.assertIn(seed1["sub_genre"], SUB_GENRES)
        self.assertIn(seed1["theme"], THEMES)
        self.assertIn(seed1["setting"], SETTINGS)

        # Test generating another seed ensures it's different
        seed2 = generate_seed(self.state_file_path)
        self.assertNotEqual(seed1["sub_genre"], seed2["sub_genre"])
        self.assertNotEqual(seed1["theme"], seed2["theme"])
        self.assertNotEqual(seed1["setting"], seed2["setting"])

if __name__ == '__main__':
    unittest.main()
