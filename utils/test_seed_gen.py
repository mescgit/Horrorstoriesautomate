import unittest
import os
import json
import tempfile
from utils.seed_gen import load_state, save_state, generate_seed, SUB_GENRES, THEMES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.state_file_path = os.path.join(self.temp_dir.name, 'test_state.txt')

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_load_state_empty(self):
        state = load_state(self.state_file_path)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        state = {'sub_genre': 'Slasher', 'theme': 'Curse', 'setting': 'Remote Cabin'}
        save_state(state, self.state_file_path)
        loaded = load_state(self.state_file_path)
        self.assertEqual(loaded, state)

    def test_generate_seed_no_repeat(self):
        # Create an initial state
        initial_state = {
            'sub_genre': SUB_GENRES[0],
            'theme': THEMES[0],
            'setting': SETTINGS[0]
        }
        save_state(initial_state, self.state_file_path)

        # Generate new seed
        new_seed = generate_seed(self.state_file_path)

        # Verify it doesn't repeat
        self.assertNotEqual(new_seed['sub_genre'], initial_state['sub_genre'])
        self.assertNotEqual(new_seed['theme'], initial_state['theme'])
        self.assertNotEqual(new_seed['setting'], initial_state['setting'])

        # Verify it's saved correctly
        loaded = load_state(self.state_file_path)
        self.assertEqual(loaded, new_seed)

if __name__ == '__main__':
    unittest.main()
