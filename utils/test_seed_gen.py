import unittest
import os
import json
import shutil
import tempfile
from utils import seed_gen

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        # Create a temporary directory
        self.test_dir = tempfile.mkdtemp()
        self.test_state_file = os.path.join(self.test_dir, 'test_state.txt')

    def tearDown(self):
        # Remove the directory after the test
        shutil.rmtree(self.test_dir)

    def test_generate_seed_structure(self):
        """Test that generate_seed returns a dictionary with the correct keys."""
        seed = seed_gen.generate_seed(self.test_state_file)
        self.assertIsInstance(seed, dict)
        self.assertIn('sub_genre', seed)
        self.assertIn('theme', seed)
        self.assertIn('setting', seed)
        self.assertIn(seed['sub_genre'], seed_gen.SUB_GENRES)
        self.assertIn(seed['theme'], seed_gen.THEMES)
        self.assertIn(seed['setting'], seed_gen.SETTINGS)

    def test_state_persistence(self):
        """Test that the state is saved and loaded correctly."""
        initial_seed = seed_gen.generate_seed(self.test_state_file)

        # Verify file exists and content matches
        with open(self.test_state_file, 'r') as f:
            saved_state = json.load(f)
        self.assertEqual(initial_seed, saved_state)

        # Generate again
        next_seed = seed_gen.generate_seed(self.test_state_file)

        # Verify file updated
        with open(self.test_state_file, 'r') as f:
            saved_state_2 = json.load(f)
        self.assertEqual(next_seed, saved_state_2)
        self.assertNotEqual(initial_seed, next_seed) # Although possible to be equal in full dict, highly unlikely.
                                                     # Wait, the prompt says "ensure the new seed does not match the theme, sub-genre, or setting of the immediate previous run."
                                                     # So it MUST be different.

    def test_avoid_previous_state(self):
        """Test that the new seed does not match the previous run's parameters."""
        # Force a specific state
        previous_state = {
            'sub_genre': seed_gen.SUB_GENRES[0],
            'theme': seed_gen.THEMES[0],
            'setting': seed_gen.SETTINGS[0]
        }
        with open(self.test_state_file, 'w') as f:
            json.dump(previous_state, f)

        new_seed = seed_gen.generate_seed(self.test_state_file)

        self.assertNotEqual(new_seed['sub_genre'], previous_state['sub_genre'])
        self.assertNotEqual(new_seed['theme'], previous_state['theme'])
        self.assertNotEqual(new_seed['setting'], previous_state['setting'])

    def test_load_state_no_file(self):
        """Test load_state returns empty dict if file does not exist."""
        # Ensure file doesn't exist
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

        state = seed_gen.load_state(self.test_state_file)
        self.assertEqual(state, {})

if __name__ == '__main__':
    unittest.main()
