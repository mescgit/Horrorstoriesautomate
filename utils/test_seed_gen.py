import unittest
import json
import os
import sys

# Add current directory to path
sys.path.append(os.getcwd())

from utils import seed_gen

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        # Backup state file if exists
        self.state_file = 'utils/state.txt'
        self.backup_file = 'utils/state.txt.bak'
        if os.path.exists(self.state_file):
            os.rename(self.state_file, self.backup_file)

        # Reset state file
        with open(self.state_file, 'w') as f:
            f.write('{}')

    def tearDown(self):
        # Restore backup
        if os.path.exists(self.state_file):
            os.remove(self.state_file)
        if os.path.exists(self.backup_file):
            os.rename(self.backup_file, self.state_file)

    def test_load_state_empty(self):
        state = seed_gen.load_state()
        self.assertEqual(state, {})

    def test_get_next_subgenre(self):
        # First one should be Cosmic Horror if no history
        self.assertEqual(seed_gen.get_next_subgenre(None), "Cosmic Horror")
        self.assertEqual(seed_gen.get_next_subgenre("Cosmic Horror"), "Slasher")
        self.assertEqual(seed_gen.get_next_subgenre("Paranormal"), "Cosmic Horror")

    def test_get_random_item(self):
        items = ["A", "B", "C"]
        recent = ["A"]
        # Should pick B or C
        choice = seed_gen.get_random_item(items, recent)
        self.assertIn(choice, ["B", "C"])

        # If all recent, should reset
        recent = ["A", "B", "C"]
        choice = seed_gen.get_random_item(items, recent)
        self.assertIn(choice, items)

    def test_main_execution(self):
        # Run main function to check if it prints json
        # Capture stdout
        from io import StringIO
        captured_output = StringIO()
        sys.stdout = captured_output
        seed_gen.main()
        sys.stdout = sys.__stdout__

        output = json.loads(captured_output.getvalue().strip())
        self.assertIn("sub_genre", output)
        self.assertIn("theme", output)
        self.assertIn("setting", output)

        # Check if state updated
        with open(self.state_file, 'r') as f:
            state = json.load(f)
            self.assertEqual(state['last_subgenre'], output['sub_genre'])

if __name__ == '__main__':
    unittest.main()
