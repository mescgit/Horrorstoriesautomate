import unittest
import json
import os
import io
import sys
from unittest.mock import patch, mock_open

# Add current directory to path so we can import seed_gen
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import seed_gen

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_state_file = os.path.join(os.path.dirname(__file__), 'test_state.txt')
        # Redirect the state file in the module to our test file
        seed_gen.STATE_FILE = self.test_state_file

    def tearDown(self):
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def test_get_random_choice_no_repeat(self):
        options = ["A", "B"]
        last_choice = "A"
        # If we force the random choice to be A initially, it should loop and pick B eventually
        # But we can't easily mock random.choice inside a loop without side_effects.
        # Instead, let's just run it many times and ensure it never returns "A" if "A" was last,
        # assuming the function logic is correct.

        # Actually, let's verify logic:
        # If options are ["A", "B"] and last is "A", it MUST return "B".

        # Mock random.choice to return A then B
        with patch('random.choice', side_effect=["A", "B"]):
             choice = seed_gen.get_random_choice(options, last_choice)
             self.assertEqual(choice, "B")

    def test_main_creates_state_file(self):
        with patch('sys.stdout', new=io.StringIO()) as fake_out:
            seed_gen.main()
            output = fake_out.getvalue().strip()

            # Check if output is valid JSON
            try:
                data = json.loads(output)
            except json.JSONDecodeError:
                self.fail("Output is not valid JSON")

            self.assertIn('sub_genre', data)
            self.assertIn('theme', data)
            self.assertIn('setting', data)

            # Check if state file was created
            self.assertTrue(os.path.exists(self.test_state_file))

    def test_rotation(self):
        # Create a state file with known values
        initial_state = {
            'sub_genre': "Cosmic Horror",
            'theme': "Isolation",
            'setting': "Abandoned Cabin"
        }
        with open(self.test_state_file, 'w') as f:
            json.dump(initial_state, f)

        # Run main
        with patch('sys.stdout', new=io.StringIO()) as fake_out:
            seed_gen.main()
            output = fake_out.getvalue().strip()
            data = json.loads(output)

            # Assert that the new values are NOT the same as initial values (probabilistic check,
            # strictly speaking, but given the logic, it should hold unless options have length 1)
            self.assertNotEqual(data['sub_genre'], initial_state['sub_genre'])
            self.assertNotEqual(data['theme'], initial_state['theme'])
            self.assertNotEqual(data['setting'], initial_state['setting'])

if __name__ == '__main__':
    unittest.main()
