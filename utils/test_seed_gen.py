import unittest
import json
import os
import tempfile
import shutil
from utils.seed_gen import load_state, save_state, generate_seed, SUB_GENRES, THEMES, SETTINGS


class TestSeedGen(unittest.TestCase):
    def setUp(self):
        # Create a temporary directory for testing
        self.test_dir = tempfile.mkdtemp()
        self.test_state_file = os.path.join(self.test_dir, "test_state.txt")

    def tearDown(self):
        # Remove the temporary directory after tests
        shutil.rmtree(self.test_dir)

    def test_load_state_missing_file(self):
        """Test loading state when file does not exist."""
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        """Test saving and then loading state."""
        data = {"sub_genre": "Cosmic Horror", "theme": "Isolation", "setting": "Deep Forest"}
        save_state(self.test_state_file, data)
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(loaded_state, data)

    def test_generate_seed_creates_file(self):
        """Test that generate_seed creates a state file if one doesn't exist."""
        seed = generate_seed(self.test_state_file)
        self.assertTrue(os.path.exists(self.test_state_file))
        self.assertIn(seed["sub_genre"], SUB_GENRES)
        self.assertIn(seed["theme"], THEMES)
        self.assertIn(seed["setting"], SETTINGS)

    def test_generate_seed_no_immediate_repetition(self):
        """Test that generate_seed avoids repeating the immediately previous choices."""
        # Force a specific state
        initial_state = {
            "sub_genre": SUB_GENRES[0],
            "theme": THEMES[0],
            "setting": SETTINGS[0]
        }
        save_state(self.test_state_file, initial_state)

        # Generate new seed
        # We might need to run this multiple times to be statistically sure,
        # but for a unit test, checking once that it's NOT the same is a basic check.
        # However, purely random *could* pick the same if the logic was wrong,
        # but our logic explicitly forbids it if len > 1.

        # Verify lists have > 1 item for this test to be valid
        self.assertTrue(len(SUB_GENRES) > 1)
        self.assertTrue(len(THEMES) > 1)
        self.assertTrue(len(SETTINGS) > 1)

        new_seed = generate_seed(self.test_state_file)

        self.assertNotEqual(new_seed["sub_genre"], initial_state["sub_genre"])
        self.assertNotEqual(new_seed["theme"], initial_state["theme"])
        self.assertNotEqual(new_seed["setting"], initial_state["setting"])

    def test_generate_seed_updates_state_file(self):
        """Test that generate_seed updates the state file with the new seed."""
        initial_state = {
            "sub_genre": "Test Genre",
            "theme": "Test Theme",
            "setting": "Test Setting"
        }
        save_state(self.test_state_file, initial_state)

        new_seed = generate_seed(self.test_state_file)

        saved_state = load_state(self.test_state_file)
        self.assertEqual(saved_state, new_seed)

if __name__ == '__main__':
    unittest.main()
