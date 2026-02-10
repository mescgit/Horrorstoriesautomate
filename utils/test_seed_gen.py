import unittest
import json
import os
import sys
from unittest.mock import patch, mock_open

# Add current directory to path so we can import seed_gen
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import seed_gen

class TestSeedGen(unittest.TestCase):

    @patch('builtins.open', new_callable=mock_open)
    @patch('os.path.exists')
    def test_first_run(self, mock_exists, mock_file):
        mock_exists.return_value = False

        # We need to capture stdout
        from io import StringIO
        captured_output = StringIO()
        sys.stdout = captured_output

        seed_gen.main()

        sys.stdout = sys.__stdout__

        output = json.loads(captured_output.getvalue())

        self.assertIn('sub_genre', output)
        self.assertIn('theme', output)
        self.assertIn('setting', output)

        # Check that file was opened for writing
        mock_file.assert_called_with(seed_gen.STATE_FILE, 'w')

    @patch('builtins.open', new_callable=mock_open, read_data='{"sub_genre": "Slasher", "theme": "Isolation", "setting": "Remote Cabin"}')
    @patch('os.path.exists')
    def test_rotation(self, mock_exists, mock_file):
        mock_exists.return_value = True

        from io import StringIO
        captured_output = StringIO()
        sys.stdout = captured_output

        seed_gen.main()

        sys.stdout = sys.__stdout__

        output = json.loads(captured_output.getvalue())

        self.assertNotEqual(output['sub_genre'], "Slasher")
        self.assertNotEqual(output['theme'], "Isolation")
        self.assertNotEqual(output['setting'], "Remote Cabin")

if __name__ == '__main__':
    unittest.main()
