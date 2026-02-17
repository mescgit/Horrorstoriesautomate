import unittest
import json
import os
import sys

# Add parent directory to path so we can import utils
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils import seed_gen

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        # Create a temporary file for state
        self.original_state_file = seed_gen.STATE_FILE
        self.temp_state_file = os.path.join(os.path.dirname(__file__), 'test_state.txt')
        seed_gen.STATE_FILE = self.temp_state_file

        # Clear any existing test state file
        if os.path.exists(self.temp_state_file):
            os.remove(self.temp_state_file)

    def tearDown(self):
        # Clean up
        if os.path.exists(self.temp_state_file):
            os.remove(self.temp_state_file)
        seed_gen.STATE_FILE = self.original_state_file

    def test_output_structure(self):
        seed = seed_gen.generate_seed()
        self.assertIn("sub_genre", seed)
        self.assertIn("theme", seed)
        self.assertIn("setting", seed)
        self.assertIn(seed["sub_genre"], seed_gen.SUB_GENRES)
        self.assertIn(seed["theme"], seed_gen.THEMES)
        self.assertIn(seed["setting"], seed_gen.SETTINGS)

    def test_no_repetition(self):
        # Force a known state
        initial_seed = {
            "sub_genre": seed_gen.SUB_GENRES[0],
            "theme": seed_gen.THEMES[0],
            "setting": seed_gen.SETTINGS[0]
        }

        # Write state
        with open(self.temp_state_file, 'w') as f:
            json.dump(initial_seed, f)

        # Generate new seed
        new_seed = seed_gen.generate_seed()

        # Verify no parameter is repeated from the immediate previous run
        self.assertNotEqual(new_seed["sub_genre"], initial_seed["sub_genre"],
                           f"Sub-genre {new_seed['sub_genre']} repeated!")
        self.assertNotEqual(new_seed["theme"], initial_seed["theme"],
                           f"Theme {new_seed['theme']} repeated!")
        self.assertNotEqual(new_seed["setting"], initial_seed["setting"],
                           f"Setting {new_seed['setting']} repeated!")

if __name__ == '__main__':
    unittest.main()
