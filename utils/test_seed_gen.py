import unittest
import os
import json
import sys
from io import StringIO
from unittest.mock import patch

# Add the parent directory to sys.path so we can import utils
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils import seed_gen

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_state_file = 'utils/test_state.txt'
        # Patch the STATE_FILE in the module
        self.original_state_file = seed_gen.STATE_FILE
        seed_gen.STATE_FILE = self.test_state_file

        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def tearDown(self):
        seed_gen.STATE_FILE = self.original_state_file
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def test_sub_genre_rotation(self):
        # Capture stdout to keep test output clean
        with patch('sys.stdout', new=StringIO()):
            # First run
            seed_gen.main()
            with open(self.test_state_file, 'r') as f:
                state = json.load(f)
            first_genre = state['last_genre']
            self.assertEqual(first_genre, "Cosmic Horror") # Expecting first in list

            # Second run
            seed_gen.main()
            with open(self.test_state_file, 'r') as f:
                state = json.load(f)
            second_genre = state['last_genre']
            self.assertEqual(second_genre, "Slasher") # Expecting second

    def test_no_immediate_repetition(self):
        # This test ensures that the same theme/setting isn't picked twice in a row.
        # Note: Since there is randomness, we might get lucky/unlucky, but the code *forces* difference.

        with patch('sys.stdout', new=StringIO()):
            seed_gen.main()
            with open(self.test_state_file, 'r') as f:
                state1 = json.load(f)

            # Force the random choice to be the same (if logic was broken)
            # effectively we rely on the logic that filters out the previous choice.

            seed_gen.main()
            with open(self.test_state_file, 'r') as f:
                state2 = json.load(f)

            # The logic in seed_gen.py is: available = [x for x in ALL if x != last]
            # So it MUST be different.
            self.assertNotEqual(state1['last_theme'], state2['last_theme'])
            self.assertNotEqual(state1['last_setting'], state2['last_setting'])

if __name__ == '__main__':
    unittest.main()
