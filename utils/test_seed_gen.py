import unittest
import json
import os
import sys
from io import StringIO

# Add the directory to path so we can import seed_gen
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import seed_gen

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        # Backup existing state file if it exists
        self.state_file = seed_gen.STATE_FILE
        self.backup_state = None
        if os.path.exists(self.state_file):
            with open(self.state_file, 'r') as f:
                self.backup_state = f.read()

    def tearDown(self):
        # Restore state file
        if self.backup_state is not None:
            with open(self.state_file, 'w') as f:
                f.write(self.backup_state)
        elif os.path.exists(self.state_file):
            os.remove(self.state_file)

    def test_seed_generation_structure(self):
        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output

        seed_gen.main()

        sys.stdout = sys.__stdout__

        output = captured_output.getvalue()
        data = json.loads(output)

        self.assertIn('sub_genre', data)
        self.assertIn('theme', data)
        self.assertIn('setting', data)

        self.assertIn(data['sub_genre'], seed_gen.SUB_GENRES)
        self.assertIn(data['theme'], seed_gen.THEMES)
        self.assertIn(data['setting'], seed_gen.SETTINGS)

    def test_rotation(self):
        # Initialize state with a specific sub-genre
        state = {"last_sub_genre": "Cosmic Horror"}
        with open(self.state_file, 'w') as f:
            json.dump(state, f)

        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output

        seed_gen.main()

        sys.stdout = sys.__stdout__

        output = captured_output.getvalue()
        data = json.loads(output)

        # Next should be Slasher
        self.assertEqual(data['sub_genre'], "Slasher")

if __name__ == '__main__':
    unittest.main()
