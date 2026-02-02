import unittest
from unittest.mock import patch, mock_open
import os
import json
from utils import seed_gen

class TestSeedGen(unittest.TestCase):

    def test_structure(self):
        """Test that generate_seed returns the expected dictionary structure."""
        # Patch open so we don't read/write actual state file
        with patch("builtins.open", mock_open(read_data="")) as mock_file:
            seed = seed_gen.generate_seed()
            self.assertIn("sub_genre", seed)
            self.assertIn("theme", seed)
            self.assertIn("setting", seed)
            self.assertIn("seed", seed)

    def test_valid_values(self):
        """Test that returned values are within valid lists."""
        with patch("builtins.open", mock_open(read_data="")) as mock_file:
            seed = seed_gen.generate_seed()
            self.assertIn(seed["sub_genre"], seed_gen.SUB_GENRES)
            self.assertIn(seed["theme"], seed_gen.THEMES)
            self.assertIn(seed["setting"], seed_gen.SETTINGS)

    def test_rotation_logic(self):
        """Test that sub-genres rotate correctly."""
        # Case 1: Last was "Cosmic Horror", next should be "Slasher"
        state_content = "sub_genre:Cosmic Horror\ntheme:A\nsetting:B\n"
        with patch("builtins.open", mock_open(read_data=state_content)) as mock_file:
            seed = seed_gen.generate_seed()
            self.assertEqual(seed["sub_genre"], "Slasher")

        # Case 2: Last was "Found Footage" (last in list), next should be "Cosmic Horror" (first)
        state_content = "sub_genre:Found Footage\ntheme:A\nsetting:B\n"
        with patch("builtins.open", mock_open(read_data=state_content)) as mock_file:
            seed = seed_gen.generate_seed()
            self.assertEqual(seed["sub_genre"], "Cosmic Horror")

    def test_no_repetition_theme_setting(self):
        """Test that theme and setting do not repeat immediately."""
        last_theme = seed_gen.THEMES[0]
        last_setting = seed_gen.SETTINGS[0]
        state_content = f"sub_genre:Slasher\ntheme:{last_theme}\nsetting:{last_setting}\n"

        # Run multiple times to ensure we never get the forbidden ones
        # We need to loop because it's random
        for _ in range(20):
             with patch("builtins.open", mock_open(read_data=state_content)) as mock_file:
                seed = seed_gen.generate_seed()
                self.assertNotEqual(seed["theme"], last_theme)
                self.assertNotEqual(seed["setting"], last_setting)

if __name__ == "__main__":
    unittest.main()
