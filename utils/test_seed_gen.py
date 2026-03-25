import unittest
import os
import json
import tempfile
from utils.seed_gen import load_state, save_state, generate_seed, SUB_GENRES, THEMES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.TemporaryDirectory()
        self.state_file = os.path.join(self.test_dir.name, 'state.txt')

    def tearDown(self):
        self.test_dir.cleanup()

    def test_load_state_empty(self):
        state = load_state(self.state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        test_state = {"sub_genre": "Slasher", "theme": "Curse", "setting": "Remote Cabin"}
        save_state(test_state, self.state_file)

        loaded_state = load_state(self.state_file)
        self.assertEqual(loaded_state, test_state)

    def test_generate_seed_first_run(self):
        seed = generate_seed(self.state_file)
        self.assertIn(seed['sub_genre'], SUB_GENRES)
        self.assertIn(seed['theme'], THEMES)
        self.assertIn(seed['setting'], SETTINGS)

        # Check that it saved correctly
        loaded_state = load_state(self.state_file)
        self.assertEqual(loaded_state, seed)

    def test_generate_seed_different_from_previous(self):
        # Initial run
        seed1 = generate_seed(self.state_file)

        # Second run
        seed2 = generate_seed(self.state_file)

        self.assertNotEqual(seed1['sub_genre'], seed2['sub_genre'])
        self.assertNotEqual(seed1['theme'], seed2['theme'])
        self.assertNotEqual(seed1['setting'], seed2['setting'])

if __name__ == '__main__':
    unittest.main()
