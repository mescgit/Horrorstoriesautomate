import unittest
import os
import json
import tempfile
import shutil
from utils import seed_gen

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        # Create a temporary directory
        self.test_dir = tempfile.mkdtemp()
        self.state_file = os.path.join(self.test_dir, 'test_state.txt')

    def tearDown(self):
        # Remove the directory after the test
        shutil.rmtree(self.test_dir)

    def test_load_state_no_file(self):
        """Test loading state when file does not exist."""
        state = seed_gen.load_state(self.state_file)
        self.assertEqual(state, {})

    def test_load_state_empty_file(self):
        """Test loading state when file is empty."""
        with open(self.state_file, 'w') as f:
            f.write('')
        state = seed_gen.load_state(self.state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        """Test saving and then loading the state."""
        test_state = {"theme": "test_theme", "sub_genre": "test_genre", "setting": "test_setting"}
        seed_gen.save_state(test_state, self.state_file)

        loaded_state = seed_gen.load_state(self.state_file)
        self.assertEqual(loaded_state, test_state)

    def test_generate_seed_structure(self):
        """Test if generated seed has correct keys."""
        seed = seed_gen.generate_seed(self.state_file)
        self.assertIn("theme", seed)
        self.assertIn("sub_genre", seed)
        self.assertIn("setting", seed)
        self.assertIn(seed["theme"], seed_gen.THEMES)
        self.assertIn(seed["sub_genre"], seed_gen.SUB_GENRES)
        self.assertIn(seed["setting"], seed_gen.SETTINGS)

    def test_generate_seed_no_repeat(self):
        """Test that generate_seed avoids repeating the immediate previous state."""
        # First generation
        seed1 = seed_gen.generate_seed(self.state_file)

        # Second generation
        seed2 = seed_gen.generate_seed(self.state_file)

        # Check that individual components are different if possible
        # Note: It's statistically possible for a random choice to match if the pool is small (1 item),
        # but our lists are > 1, so the while loop in generate_seed ensures they are different.

        self.assertNotEqual(seed1["theme"], seed2["theme"])
        self.assertNotEqual(seed1["sub_genre"], seed2["sub_genre"])
        self.assertNotEqual(seed1["setting"], seed2["setting"])

    def test_generate_seed_persistence(self):
        """Test that generate_seed updates the state file."""
        seed = seed_gen.generate_seed(self.state_file)
        loaded_state = seed_gen.load_state(self.state_file)
        self.assertEqual(seed, loaded_state)

if __name__ == '__main__':
    unittest.main()
