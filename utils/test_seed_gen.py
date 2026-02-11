import unittest
import json
import os
import shutil
import seed_gen
from io import StringIO
from unittest.mock import patch, MagicMock

class TestSeedGen(unittest.TestCase):

    def setUp(self):
        # Backup original state file if it exists
        self.original_state_file = seed_gen.STATE_FILE
        self.test_state_file = os.path.join(os.path.dirname(__file__), 'test_state.txt')
        seed_gen.STATE_FILE = self.test_state_file

        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def tearDown(self):
        # Clean up test state file
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

        # Restore original state file path
        seed_gen.STATE_FILE = self.original_state_file

    def test_random_selection(self):
        # Test basic random selection
        options = ["A", "B", "C"]
        choice = seed_gen.get_random_choice(options, None)
        self.assertIn(choice, options)

    def test_avoid_repetition(self):
        # Test that it avoids picking the same option as the last one
        options = ["A", "B", "C"]
        previous_choice = "A"

        # Try multiple times to ensure it never picks 'A'
        for _ in range(20):
            choice = seed_gen.get_random_choice(options, previous_choice)
            self.assertNotEqual(choice, previous_choice)
            self.assertIn(choice, options)

    def test_state_persistence(self):
        # Run main to generate a state
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            seed_gen.main()
            output = mock_stdout.getvalue()

            # Check output is valid JSON
            try:
                state = json.loads(output)
            except json.JSONDecodeError:
                self.fail(f"Output is not valid JSON: {output}")

            # Check state file exists
            self.assertTrue(os.path.exists(self.test_state_file))

            # Check state file content matches output
            with open(self.test_state_file, 'r') as f:
                saved_state = json.load(f)
                self.assertEqual(saved_state, state)

    def test_rotation(self):
        # Seed an initial state
        initial_state = {
            'sub_genre': seed_gen.SUB_GENRES[0],
            'theme': seed_gen.THEMES[0],
            'setting': seed_gen.SETTINGS[0]
        }
        with open(self.test_state_file, 'w') as f:
            json.dump(initial_state, f)

        # Run main to generate new state
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            seed_gen.main()
            output = mock_stdout.getvalue()
            new_state = json.loads(output)

            # Assert new choices are different from initial state
            self.assertNotEqual(new_state['sub_genre'], initial_state['sub_genre'])
            self.assertNotEqual(new_state['theme'], initial_state['theme'])
            self.assertNotEqual(new_state['setting'], initial_state['setting'])

    def test_empty_state_file(self):
         # Create an empty state file
        with open(self.test_state_file, 'w') as f:
            f.write("")

        # Should not crash and generate a valid state
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            seed_gen.main()
            output = mock_stdout.getvalue()
            try:
                json.loads(output)
            except json.JSONDecodeError:
                self.fail("Output is not valid JSON when state file is empty")

    def test_corrupted_state_file(self):
         # Create a corrupted state file
        with open(self.test_state_file, 'w') as f:
            f.write("{invalid_json")

        # Should not crash and generate a valid state
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            seed_gen.main()
            output = mock_stdout.getvalue()
            try:
                json.loads(output)
            except json.JSONDecodeError:
                self.fail("Output is not valid JSON when state file is corrupted")

if __name__ == '__main__':
    unittest.main()
