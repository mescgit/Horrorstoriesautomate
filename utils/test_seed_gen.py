import unittest
import json
import os
import seed_gen

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_state_file = 'test_state.txt'
        seed_gen.STATE_FILE = self.test_state_file

    def tearDown(self):
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def test_load_state_empty(self):
        state = seed_gen.load_state()
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        test_data = {'sub_genre': 'Test Genre'}
        seed_gen.save_state(test_data)
        loaded_state = seed_gen.load_state()
        self.assertEqual(loaded_state, test_data)

    def test_get_random_choice_avoidance(self):
        choices = ['A', 'B', 'C']
        last_choice = 'A'
        # Run multiple times to ensure 'A' is never picked
        for _ in range(50):
            choice = seed_gen.get_random_choice(choices, last_choice)
            self.assertNotEqual(choice, 'A')
            self.assertIn(choice, choices)

    def test_main_runs(self):
        # Just ensure it runs without error and outputs valid JSON
        # We need to capture stdout
        from io import StringIO
        import sys

        captured_output = StringIO()
        sys.stdout = captured_output
        seed_gen.main()
        sys.stdout = sys.__stdout__

        output = captured_output.getvalue().strip()
        try:
            data = json.loads(output)
            self.assertIn('sub_genre', data)
            self.assertIn('theme', data)
            self.assertIn('setting', data)
        except json.JSONDecodeError:
            self.fail("Output is not valid JSON")

if __name__ == '__main__':
    unittest.main()
