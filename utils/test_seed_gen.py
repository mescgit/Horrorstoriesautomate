import unittest
import json
import os
import sys

# Add the parent directory to sys.path so we can import utils
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils.seed_gen import get_state, update_state, SUB_GENRES, THEMES, SETTINGS
from utils import seed_gen

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        # Backup existing state
        self.state_file = os.path.join(os.path.dirname(__file__), "state.txt")
        if os.path.exists(self.state_file):
            with open(self.state_file, "r") as f:
                self.original_state = f.read()
        else:
            self.original_state = None

    def tearDown(self):
        # Restore original state
        if self.original_state:
            with open(self.state_file, "w") as f:
                f.write(self.original_state)
        elif os.path.exists(self.state_file):
            os.remove(self.state_file)

    def test_generate_seed_validity(self):
        """Test that generate_seed produces valid options."""
        # Clean state for a fresh start
        if os.path.exists(self.state_file):
            os.remove(self.state_file)

        # Capture stdout to avoid cluttering test output
        from io import StringIO
        captured_output = StringIO()
        sys.stdout = captured_output

        try:
            seed_gen.generate_seed()
        finally:
            sys.stdout = sys.__stdout__

        state = get_state()
        self.assertIn(state["sub_genre"], SUB_GENRES)
        self.assertIn(state["theme"], THEMES)
        self.assertIn(state["setting"], SETTINGS)

    def test_no_repetition(self):
        """Test that consecutive runs do not repeat the immediate previous selection."""
        # Set an initial state
        initial_state = {
            "sub_genre": SUB_GENRES[0],
            "theme": THEMES[0],
            "setting": SETTINGS[0]
        }
        update_state(initial_state)

        # Capture stdout
        from io import StringIO
        captured_output = StringIO()
        sys.stdout = captured_output

        try:
            seed_gen.generate_seed()
        finally:
            sys.stdout = sys.__stdout__

        new_state = get_state()
        self.assertNotEqual(new_state["sub_genre"], initial_state["sub_genre"])
        self.assertNotEqual(new_state["theme"], initial_state["theme"])
        self.assertNotEqual(new_state["setting"], initial_state["setting"])

if __name__ == "__main__":
    unittest.main()
