import unittest
import os
import tempfile
import json
from utils.seed_gen import load_state, save_state, generate_seed, THEMES, SETTINGS, SUB_GENRES

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.state_file_path = os.path.join(self.temp_dir.name, 'state.txt')

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_load_state_missing(self):
        state = load_state(self.state_file_path)
        self.assertEqual(state, {})

    def test_load_state_empty(self):
        with open(self.state_file_path, 'w') as f:
            f.write('')
        state = load_state(self.state_file_path)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        state = {'theme': 'Curse', 'setting': 'Remote Cabin', 'sub_genre': 'Slasher'}
        save_state(state, self.state_file_path)
        loaded_state = load_state(self.state_file_path)
        self.assertEqual(loaded_state, state)

    def test_generate_seed_first_run(self):
        seed = generate_seed(self.state_file_path)
        self.assertIn(seed['theme'], THEMES)
        self.assertIn(seed['setting'], SETTINGS)
        self.assertIn(seed['sub_genre'], SUB_GENRES)

    def test_generate_seed_consecutive_runs(self):
        seed1 = generate_seed(self.state_file_path)
        seed2 = generate_seed(self.state_file_path)

        self.assertNotEqual(seed1['theme'], seed2['theme'])
        self.assertNotEqual(seed1['setting'], seed2['setting'])
        self.assertNotEqual(seed1['sub_genre'], seed2['sub_genre'])

if __name__ == '__main__':
    unittest.main()
