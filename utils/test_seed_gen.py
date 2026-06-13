import unittest
import os
import json
from seed_gen import load_state, save_state, generate_seed, SUB_GENRES, SETTINGS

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
        test_state = {'last_genre': 'Slasher', 'last_setting': 'Remote Cabin'}
        save_state(test_state, self.test_state_file)
        loaded_state = load_state(self.test_state_file)
        self.assertEqual(test_state, loaded_state)

    def test_load_state_corrupt_json(self):
        with open(self.test_state_file, 'w') as f:
            f.write("corrupted json {")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_generate_seed(self):
        seed = generate_seed(self.test_state_file)
        self.assertIn(seed['genre'], SUB_GENRES)
        self.assertIn(seed['setting'], SETTINGS)

        # Verify state is saved
        state = load_state(self.test_state_file)
        self.assertEqual(state['last_genre'], seed['genre'])
        self.assertEqual(state['last_setting'], seed['setting'])

    def test_generate_seed_no_repetition(self):
        # Initial seed
        seed1 = generate_seed(self.test_state_file)

        # Next seed
        seed2 = generate_seed(self.test_state_file)

        self.assertNotEqual(seed1['genre'], seed2['genre'])
        self.assertNotEqual(seed1['setting'], seed2['setting'])

if __name__ == '__main__':
    unittest.main()
