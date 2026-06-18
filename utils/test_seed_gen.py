import json
import os
import unittest
from typing import Dict

from seed_gen import generate_seed, load_state, save_state, SETTINGS, SUB_GENRES


class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_state_file = "utils/test_state.txt"
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def tearDown(self):
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def test_load_state_empty(self):
        """Test loading state when file doesn't exist."""
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_load_state_corrupted(self):
        """Test loading state when file contains invalid JSON."""
        with open(self.test_state_file, "w") as f:
            f.write("invalid json")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        """Test saving and then loading a state."""
        state = {"last_genre": "Slasher", "last_setting": "Remote Cabin"}
        save_state(state, self.test_state_file)
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(state, loaded_state)

    def test_generate_seed_no_repetition(self):
        """Test that generate_seed doesn't repeat the previous genre/setting."""
        initial_state = {"last_genre": "Slasher", "last_setting": "Remote Cabin"}
        save_state(initial_state, self.test_state_file)

        new_seed = generate_seed(self.test_state_file)

        self.assertNotEqual(new_seed["last_genre"], "Slasher")
        self.assertNotEqual(new_seed["last_setting"], "Remote Cabin")
        self.assertIn(new_seed["last_genre"], SUB_GENRES)
        self.assertIn(new_seed["last_setting"], SETTINGS)

    def test_generate_seed_empty_state(self):
        """Test generating a seed with an empty state."""
        seed = generate_seed(self.test_state_file)
        self.assertIn(seed["last_genre"], SUB_GENRES)
        self.assertIn(seed["last_setting"], SETTINGS)


if __name__ == "__main__":
    unittest.main()
