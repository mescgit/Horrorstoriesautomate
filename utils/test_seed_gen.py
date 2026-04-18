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

    def test_load_state(self):
        # Test loading from missing file
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

        # Test loading from existing file
        test_state = {"sub_genre": "Slasher", "theme": "Curse", "setting": "Remote Cabin"}
        with open(self.test_state_file, 'w') as f:
            json.dump(test_state, f)

        loaded_state = load_state(self.test_state_file)
        self.assertEqual(loaded_state, test_state)

    def test_save_state(self):
        test_state = {"sub_genre": "Cosmic Horror", "theme": "Isolation", "setting": "Deep Forest"}
        save_state(test_state, self.test_state_file)

        self.assertTrue(os.path.exists(self.test_state_file))
        with open(self.test_state_file, 'r') as f:
            loaded_state = json.load(f)
        self.assertEqual(loaded_state, test_state)

    def test_generate_seed(self):
        # Generate initial seed
        seed1 = generate_seed(self.test_state_file)

        self.assertIn(seed1['sub_genre'], SUB_GENRES)
        self.assertIn(seed1['theme'], THEMES)
        self.assertIn(seed1['setting'], SETTINGS)

        # Generate second seed and ensure it doesn't duplicate the first
        seed2 = generate_seed(self.test_state_file)

        self.assertNotEqual(seed1['sub_genre'], seed2['sub_genre'])
        self.assertNotEqual(seed1['theme'], seed2['theme'])
        self.assertNotEqual(seed1['setting'], seed2['setting'])

if __name__ == '__main__':
    unittest.main()
