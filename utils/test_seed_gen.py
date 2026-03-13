import unittest
import os
import json
import tempfile
from utils.seed_gen import load_state, save_state, generate_seed, SUB_GENRES, THEMES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.TemporaryDirectory()
        self.state_file_path = os.path.join(self.test_dir.name, "state.txt")

    def tearDown(self):
        self.test_dir.cleanup()

    def test_load_state_missing_file(self):
        state = load_state(self.state_file_path)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        test_state = {"sub_genre": "Slasher", "theme": "Curse", "setting": "Remote Cabin"}
        save_state(test_state, self.state_file_path)
        self.assertTrue(os.path.exists(self.state_file_path))

        loaded_state = load_state(self.state_file_path)
        self.assertEqual(loaded_state, test_state)

    def test_generate_seed_no_prev_state(self):
        seed = generate_seed(self.state_file_path)
        self.assertIn(seed["sub_genre"], SUB_GENRES)
        self.assertIn(seed["theme"], THEMES)
        self.assertIn(seed["setting"], SETTINGS)

        saved_state = load_state(self.state_file_path)
        self.assertEqual(seed, saved_state)

    def test_generate_seed_with_prev_state(self):
        test_state = {"sub_genre": "Slasher", "theme": "Curse", "setting": "Remote Cabin"}
        save_state(test_state, self.state_file_path)

        seed = generate_seed(self.state_file_path)
        self.assertIn(seed["sub_genre"], SUB_GENRES)
        self.assertIn(seed["theme"], THEMES)
        self.assertIn(seed["setting"], SETTINGS)

        self.assertNotEqual(seed["sub_genre"], "Slasher")
        self.assertNotEqual(seed["theme"], "Curse")
        self.assertNotEqual(seed["setting"], "Remote Cabin")

if __name__ == '__main__':
    unittest.main()
