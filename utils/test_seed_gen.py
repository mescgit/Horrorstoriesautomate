import unittest
import os
import json
import tempfile
from utils import seed_gen

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        # Create a temporary file for state
        self.fd, self.state_file_path = tempfile.mkstemp()
        os.close(self.fd)

    def tearDown(self):
        # Remove the temporary file
        os.remove(self.state_file_path)

    def test_generate_seed_structure(self):
        seed = seed_gen.generate_seed(self.state_file_path)
        self.assertIsInstance(seed, dict)
        self.assertIn("theme", seed)
        self.assertIn("sub_genre", seed)
        self.assertIn("setting", seed)
        self.assertIn(seed["theme"], seed_gen.THEMES)
        self.assertIn(seed["sub_genre"], seed_gen.SUB_GENRES)
        self.assertIn(seed["setting"], seed_gen.SETTINGS)

    def test_no_consecutive_repetition(self):
        # Force a specific state
        initial_state = {
            "theme": seed_gen.THEMES[0],
            "sub_genre": seed_gen.SUB_GENRES[0],
            "setting": seed_gen.SETTINGS[0]
        }
        with open(self.state_file_path, "w") as f:
            json.dump(initial_state, f)

        # Generate a new seed
        new_seed = seed_gen.generate_seed(self.state_file_path)

        # Assert that the new seed is different from the initial state
        self.assertNotEqual(new_seed["theme"], initial_state["theme"])
        self.assertNotEqual(new_seed["sub_genre"], initial_state["sub_genre"])
        self.assertNotEqual(new_seed["setting"], initial_state["setting"])

    def test_state_persistence(self):
        seed1 = seed_gen.generate_seed(self.state_file_path)

        # Verify state file content matches the seed
        with open(self.state_file_path, "r") as f:
            state_content = json.load(f)

        self.assertEqual(seed1, state_content)

        seed2 = seed_gen.generate_seed(self.state_file_path)

        # Verify state file updated
        with open(self.state_file_path, "r") as f:
            state_content_2 = json.load(f)

        self.assertEqual(seed2, state_content_2)
        self.assertNotEqual(seed1, seed2) # Assuming randomness doesn't accidentally pick same (which is guaranteed by logic now)

if __name__ == '__main__':
    unittest.main()
