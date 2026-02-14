import unittest
from unittest.mock import patch
import json
import os
import sys
from io import StringIO
import seed_gen

class TestSeedGen(unittest.TestCase):

    def setUp(self):
        self.held, sys.stdout = sys.stdout, StringIO()

    def tearDown(self):
        sys.stdout = self.held

    @patch('seed_gen.STATE_FILE', 'test_state.txt')
    def test_generate_seed_structure(self):
        # Ensure test state file doesn't exist
        if os.path.exists('test_state.txt'):
            os.remove('test_state.txt')

        seed_gen.generate_seed()
        output = sys.stdout.getvalue().strip()
        try:
            data = json.loads(output)
        except json.JSONDecodeError:
            self.fail(f"Output is not valid JSON: {output}")

        self.assertIn('theme', data)
        self.assertIn('sub_genre', data)
        self.assertIn('setting', data)
        self.assertIn(data['theme'], seed_gen.THEMES)
        self.assertIn(data['sub_genre'], seed_gen.SUB_GENRES)
        self.assertIn(data['setting'], seed_gen.SETTINGS)

        # Check if state file was created
        self.assertTrue(os.path.exists('test_state.txt'))

        # Cleanup
        if os.path.exists('test_state.txt'):
            os.remove('test_state.txt')

    @patch('seed_gen.STATE_FILE', 'test_state.txt')
    def test_no_repetition(self):
        # Create a state file with known values
        initial_state = {
            'theme': seed_gen.THEMES[0],
            'sub_genre': seed_gen.SUB_GENRES[0],
            'setting': seed_gen.SETTINGS[0]
        }
        with open('test_state.txt', 'w') as f:
            json.dump(initial_state, f)

        seed_gen.generate_seed()
        output = sys.stdout.getvalue().strip()
        data = json.loads(output)

        # Since the list has > 1 item, the new selection MUST be different
        self.assertNotEqual(data['theme'], initial_state['theme'])
        self.assertNotEqual(data['sub_genre'], initial_state['sub_genre'])
        self.assertNotEqual(data['setting'], initial_state['setting'])

        # Cleanup
        if os.path.exists('test_state.txt'):
            os.remove('test_state.txt')

if __name__ == '__main__':
    unittest.main()
