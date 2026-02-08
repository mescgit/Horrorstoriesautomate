import unittest
import os
import json
import seed_gen

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_state_file = os.path.join(os.path.dirname(__file__), 'test_state.txt')
        seed_gen.STATE_FILE = self.test_state_file

    def tearDown(self):
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def test_rotation(self):
        # First run
        seed_gen.main()
        with open(self.test_state_file, 'r') as f:
            state1 = json.load(f)

        # Second run
        seed_gen.main()
        with open(self.test_state_file, 'r') as f:
            state2 = json.load(f)

        self.assertNotEqual(state1['last_sub_genre'], state2['last_sub_genre'])
        self.assertNotEqual(state1['last_theme'], state2['last_theme'])
        self.assertNotEqual(state1['last_setting'], state2['last_setting'])

if __name__ == '__main__':
    unittest.main()
