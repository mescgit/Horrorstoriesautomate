import unittest
import os
import json
import tempfile
from unittest.mock import patch
from io import StringIO
from utils.seed_gen import load_state, save_state, generate_seed, SUB_GENRES, THEMES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        # Create a temporary file for testing
        self.test_dir = tempfile.TemporaryDirectory()
        self.state_file_path = os.path.join(self.test_dir.name, 'test_state.txt')

    def tearDown(self):
        # Cleanup the temporary directory
        self.test_dir.cleanup()

    def test_load_state_missing(self):
        # When file is missing, should return empty dict
        result = load_state(self.state_file_path)
        self.assertEqual(result, {})

    def test_save_and_load_state(self):
        # Save state and check if load_state retrieves it correctly
        test_state = {'sub_genre': 'Cosmic Horror', 'theme': 'Isolation', 'setting': 'Remote Cabin'}
        save_state(test_state, self.state_file_path)

        result = load_state(self.state_file_path)
        self.assertEqual(result, test_state)

    def test_generate_seed_different_from_previous(self):
        # Setup initial state
        initial_state = {'sub_genre': 'Cosmic Horror', 'theme': 'Isolation', 'setting': 'Remote Cabin'}
        save_state(initial_state, self.state_file_path)

        # Generate seed
        with patch('sys.stdout', new=StringIO()) as fake_stdout:
            new_state = generate_seed(self.state_file_path)
            output = fake_stdout.getvalue().strip()

        # Verify JSON output is printed correctly
        self.assertEqual(json.loads(output), new_state)

        # Verify new state is different from previous
        self.assertNotEqual(new_state.get('sub_genre'), initial_state.get('sub_genre'))
        self.assertNotEqual(new_state.get('theme'), initial_state.get('theme'))
        self.assertNotEqual(new_state.get('setting'), initial_state.get('setting'))

        # Verify values are valid
        self.assertIn(new_state.get('sub_genre'), SUB_GENRES)
        self.assertIn(new_state.get('theme'), THEMES)
        self.assertIn(new_state.get('setting'), SETTINGS)

        # Verify file is updated
        saved_state = load_state(self.state_file_path)
        self.assertEqual(saved_state, new_state)

if __name__ == '__main__':
    unittest.main()
