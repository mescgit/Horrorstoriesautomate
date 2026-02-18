import unittest
import json
import os
import sys
from unittest.mock import patch, mock_open

# Add utils to path to ensure import works correctly
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import seed_gen

class TestSeedGen(unittest.TestCase):

    def test_constants(self):
        self.assertTrue(len(seed_gen.THEMES) > 0)
        self.assertTrue(len(seed_gen.SUB_GENRES) > 0)
        self.assertTrue(len(seed_gen.SETTINGS) > 0)

    @patch("builtins.open", new_callable=mock_open)
    @patch("os.path.exists")
    def test_load_state_exists(self, mock_exists, mock_file):
        mock_exists.return_value = True
        mock_file.return_value.read.return_value = '{"theme": "A", "sub_genre": "B", "setting": "C"}'

        state = seed_gen.load_state()
        self.assertEqual(state, {"theme": "A", "sub_genre": "B", "setting": "C"})

    @patch("os.path.exists")
    def test_load_state_not_exists(self, mock_exists):
        mock_exists.return_value = False
        state = seed_gen.load_state()
        self.assertIsNone(state)

    @patch("seed_gen.load_state")
    @patch("seed_gen.save_state")
    def test_generate_seed_unique(self, mock_save, mock_load):
        # Mock previous state
        mock_load.return_value = {
            "theme": seed_gen.THEMES[0],
            "sub_genre": seed_gen.SUB_GENRES[0],
            "setting": seed_gen.SETTINGS[0]
        }

        # Run generator multiple times to ensure stability
        for _ in range(10):
            new_seed = seed_gen.generate_seed()

            # Verify strict inequality
            self.assertNotEqual(new_seed["theme"], seed_gen.THEMES[0], f"Theme match: {new_seed['theme']}")
            self.assertNotEqual(new_seed["sub_genre"], seed_gen.SUB_GENRES[0], f"Sub-genre match: {new_seed['sub_genre']}")
            self.assertNotEqual(new_seed["setting"], seed_gen.SETTINGS[0], f"Setting match: {new_seed['setting']}")

            # Verify structure
            self.assertIn("theme", new_seed)
            self.assertIn("sub_genre", new_seed)
            self.assertIn("setting", new_seed)

    @patch("seed_gen.load_state")
    @patch("seed_gen.save_state")
    def test_generate_seed_first_run(self, mock_save, mock_load):
        mock_load.return_value = None
        new_seed = seed_gen.generate_seed()

        self.assertIn(new_seed["theme"], seed_gen.THEMES)
        self.assertIn(new_seed["sub_genre"], seed_gen.SUB_GENRES)
        self.assertIn(new_seed["setting"], seed_gen.SETTINGS)

        mock_save.assert_called_once()

if __name__ == "__main__":
    unittest.main()
