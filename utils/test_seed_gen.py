import unittest
import os
import json
import tempfile
import sys
from io import StringIO
from utils import seed_gen

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        # Create a temporary file for state
        self.fd, self.state_file = tempfile.mkstemp()
        os.close(self.fd)
        # Capture stdout to prevent clutter during tests
        self.held_stdout = sys.stdout
        sys.stdout = StringIO()

    def tearDown(self):
        # Remove the temporary file
        if os.path.exists(self.state_file):
            os.remove(self.state_file)
        # Restore stdout
        sys.stdout = self.held_stdout

    def test_generate_seed_creates_valid_seed(self):
        seed = seed_gen.generate_seed(self.state_file)
        self.assertIn(seed['theme'], seed_gen.THEMES)
        self.assertIn(seed['sub_genre'], seed_gen.SUB_GENRES)
        self.assertIn(seed['setting'], seed_gen.SETTINGS)

    def test_state_persistence(self):
        seed1 = seed_gen.generate_seed(self.state_file)

        # Verify state file content
        with open(self.state_file, 'r') as f:
            state = json.load(f)

        self.assertEqual(state, seed1)

    def test_no_immediate_repetition(self):
        # Seed the state file with specific values
        initial_state = {
            'theme': seed_gen.THEMES[0],
            'sub_genre': seed_gen.SUB_GENRES[0],
            'setting': seed_gen.SETTINGS[0]
        }
        with open(self.state_file, 'w') as f:
            json.dump(initial_state, f)

        # Generate new seed
        seed = seed_gen.generate_seed(self.state_file)

        self.assertNotEqual(seed['theme'], initial_state['theme'])
        self.assertNotEqual(seed['sub_genre'], initial_state['sub_genre'])
        self.assertNotEqual(seed['setting'], initial_state['setting'])

    def test_load_state_nonexistent_file(self):
        # Ensure it handles missing file gracefully
        if os.path.exists(self.state_file):
            os.remove(self.state_file)
        state = seed_gen.load_state(self.state_file)
        self.assertEqual(state, {})

if __name__ == '__main__':
    unittest.main()
