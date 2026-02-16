import unittest
import json
import os
import sys

# Ensure we can import seed_gen
sys.path.append(os.path.dirname(__file__))
import seed_gen

class TestSeedGen(unittest.TestCase):

    def setUp(self):
        # Backup original state file if it exists
        self.state_file = seed_gen.STATE_FILE
        if os.path.exists(self.state_file):
            with open(self.state_file, 'r') as f:
                self.original_state = f.read()
            os.remove(self.state_file)
        else:
            self.original_state = None

    def tearDown(self):
        # Restore original state file
        if self.original_state:
            with open(self.state_file, 'w') as f:
                f.write(self.original_state)
        elif os.path.exists(self.state_file):
            os.remove(self.state_file)

    def test_first_run(self):
        """Test that the first run generates a valid seed."""
        seed = seed_gen.generate_seed()
        self.assertIn(seed['sub_genre'], seed_gen.SUB_GENRES)
        self.assertIn(seed['theme'], seed_gen.THEMES)
        self.assertIn(seed['setting'], seed_gen.SETTINGS)

        # Check if state file was created
        self.assertTrue(os.path.exists(self.state_file))
        with open(self.state_file, 'r') as f:
            saved_state = json.load(f)
        self.assertEqual(saved_state, seed)

    def test_no_repetition(self):
        """Test that the generator avoids repeating the previous seed's components."""
        # Create a mock previous state
        previous_seed = {
            'sub_genre': seed_gen.SUB_GENRES[0],
            'theme': seed_gen.THEMES[0],
            'setting': seed_gen.SETTINGS[0]
        }
        with open(self.state_file, 'w') as f:
            json.dump(previous_seed, f)

        # Run generator multiple times to ensure it never picks the same components
        for _ in range(10):
            new_seed = seed_gen.generate_seed()
            self.assertNotEqual(new_seed['sub_genre'], previous_seed['sub_genre'])
            self.assertNotEqual(new_seed['theme'], previous_seed['theme'])
            self.assertNotEqual(new_seed['setting'], previous_seed['setting'])

            # Update previous seed for next iteration
            previous_seed = new_seed

    def test_state_persistence(self):
        """Test that the state is correctly saved and loaded."""
        seed1 = seed_gen.generate_seed()

        # Verify saved state
        with open(self.state_file, 'r') as f:
            saved_state = json.load(f)
        self.assertEqual(saved_state, seed1)

        # Generate again
        seed2 = seed_gen.generate_seed()

        # Verify state updated
        with open(self.state_file, 'r') as f:
            saved_state = json.load(f)
        self.assertEqual(saved_state, seed2)
        self.assertNotEqual(seed1, seed2)

if __name__ == '__main__':
    unittest.main()
