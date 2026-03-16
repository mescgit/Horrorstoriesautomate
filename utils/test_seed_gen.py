import unittest
import os
import json
import tempfile
from utils.seed_gen import load_state, save_state, generate_seed, THEMES, SUB_GENRES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.TemporaryDirectory()
        self.state_file_path = os.path.join(self.test_dir.name, 'state.txt')

    def tearDown(self):
        self.test_dir.cleanup()

    def test_load_state_missing(self):
        state = load_state(self.state_file_path)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        state_to_save = {'theme': 'Isolation', 'sub_genre': 'Cosmic Horror', 'setting': 'Remote Cabin'}
        save_state(state_to_save, self.state_file_path)
        loaded_state = load_state(self.state_file_path)
        self.assertEqual(loaded_state, state_to_save)

    def test_generate_seed_no_state(self):
        seed = generate_seed(self.state_file_path)
        self.assertIn(seed['theme'], THEMES)
        self.assertIn(seed['sub_genre'], SUB_GENRES)
        self.assertIn(seed['setting'], SETTINGS)

    def test_generate_seed_with_state(self):
        initial_state = {'theme': 'Isolation', 'sub_genre': 'Cosmic Horror', 'setting': 'Remote Cabin'}
        save_state(initial_state, self.state_file_path)

        seed = generate_seed(self.state_file_path)

        self.assertNotEqual(seed['theme'], initial_state['theme'])
        self.assertNotEqual(seed['sub_genre'], initial_state['sub_genre'])
        self.assertNotEqual(seed['setting'], initial_state['setting'])

        self.assertIn(seed['theme'], THEMES)
        self.assertIn(seed['sub_genre'], SUB_GENRES)
        self.assertIn(seed['setting'], SETTINGS)

if __name__ == '__main__':
    unittest.main()
