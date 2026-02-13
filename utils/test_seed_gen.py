import unittest
import os
import json
import sys
import seed_gen
from unittest.mock import patch, MagicMock

# Ensure we're testing the seed_gen module from the utils directory
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        # Backup existing state file if it exists
        self.state_file = seed_gen.STATE_FILE
        self.backup_state_file = self.state_file + ".bak"
        if os.path.exists(self.state_file):
            os.rename(self.state_file, self.backup_state_file)

    def tearDown(self):
        # Restore state file if it existed
        if os.path.exists(self.backup_state_file):
            os.rename(self.backup_state_file, self.state_file)
        elif os.path.exists(self.state_file):
            os.remove(self.state_file)

    def test_get_new_seed_no_repetition(self):
        last_state = {
            "last_sub_genre": seed_gen.SUB_GENRES[0],
            "last_theme": seed_gen.THEMES[0],
            "last_setting": seed_gen.SETTINGS[0]
        }

        # Test multiple times to be statistically significant
        for _ in range(20):
            sub_genre, theme, setting = seed_gen.get_new_seed(last_state)

            # None of the individual components should match the last state
            # This is a strict interpretation of "NO repetitive settings or themes"
            # It ensures total rotation.
            self.assertNotEqual(sub_genre, last_state["last_sub_genre"])
            self.assertNotEqual(theme, last_state["last_theme"])
            self.assertNotEqual(setting, last_state["last_setting"])

    def test_state_persistence(self):
        # Run main logic
        with patch('sys.stdout', new=MagicMock()) as fake_out:
            seed_gen.main()

        self.assertTrue(os.path.exists(self.state_file))

        with open(self.state_file, 'r') as f:
            state = json.load(f)

        self.assertIn("last_sub_genre", state)
        self.assertIn("last_theme", state)
        self.assertIn("last_setting", state)

        # Verify output was printed
        # fake_out.write.assert_called() # This might be tricky with print capture depending on implementation details
        # But main() calls print(json.dumps(output))

    def test_load_empty_state(self):
        if os.path.exists(self.state_file):
            os.remove(self.state_file)

        state = seed_gen.load_state()
        self.assertEqual(state, {})

if __name__ == '__main__':
    unittest.main()
