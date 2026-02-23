import unittest
import os
import json
import tempfile
from utils.seed_gen import load_state, save_state, generate_seed, THEMES, SUB_GENRES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.TemporaryDirectory()
        self.test_state_file = os.path.join(self.test_dir.name, 'state.txt')

    def tearDown(self):
        self.test_dir.cleanup()

    def test_load_state_missing_file(self):
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        state = {'theme': 'Isolation', 'sub_genre': 'Slasher', 'setting': 'Remote Cabin'}
        save_state(state, self.test_state_file)
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(loaded_state, state)

    def test_generate_seed(self):
        seed = generate_seed(self.test_state_file)
        self.assertIn(seed['theme'], THEMES)
        self.assertIn(seed['sub_genre'], SUB_GENRES)
        self.assertIn(seed['setting'], SETTINGS)

        # Check if state is saved
        saved_state = load_state(self.test_state_file)
        self.assertEqual(saved_state, seed)

    def test_generate_seed_different_from_previous(self):
        # Set a previous state
        prev_theme = THEMES[0]
        prev_sub_genre = SUB_GENRES[0]
        prev_setting = SETTINGS[0]

        save_state({
            'theme': prev_theme,
            'sub_genre': prev_sub_genre,
            'setting': prev_setting
        }, self.test_state_file)

        seed = generate_seed(self.test_state_file)

        self.assertNotEqual(seed['theme'], prev_theme)
        self.assertNotEqual(seed['sub_genre'], prev_sub_genre)
        self.assertNotEqual(seed['setting'], prev_setting)

if __name__ == '__main__':
    unittest.main()
