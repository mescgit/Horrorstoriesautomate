import unittest
import os
import json
from utils.seed_gen import load_state, save_state, generate_seed, SUB_GENRES, THEMES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_state_file = 'utils/test_state.txt'
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def tearDown(self):
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def test_load_state_empty(self):
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        state = {'sub_genre': 'Cosmic Horror', 'theme': 'Isolation', 'setting': 'Remote Cabin'}
        save_state(state, self.test_state_file)
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(state, loaded_state)

    def test_generate_seed_unique(self):
        initial_state = {'sub_genre': 'Cosmic Horror', 'theme': 'Isolation', 'setting': 'Remote Cabin'}
        save_state(initial_state, self.test_state_file)

        new_seed = generate_seed(self.test_state_file)

        self.assertNotEqual(new_seed['sub_genre'], initial_state['sub_genre'])
        self.assertNotEqual(new_seed['theme'], initial_state['theme'])
        self.assertNotEqual(new_seed['setting'], initial_state['setting'])

        self.assertIn(new_seed['sub_genre'], SUB_GENRES)
        self.assertIn(new_seed['theme'], THEMES)
        self.assertIn(new_seed['setting'], SETTINGS)

    def test_generate_seed_empty_state(self):
        new_seed = generate_seed(self.test_state_file)
        self.assertIn(new_seed['sub_genre'], SUB_GENRES)
        self.assertIn(new_seed['theme'], THEMES)
        self.assertIn(new_seed['setting'], SETTINGS)

if __name__ == '__main__':
    unittest.main()
