import unittest
import os
import json
from seed_gen import load_state, save_state, generate_seed, SUB_GENRES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_state_file = "utils/test_state.txt"
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def tearDown(self):
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def test_load_state_invalid_json(self):
        with open(self.test_state_file, "w") as f:
            f.write("invalid json data")

        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_save_state(self):
        test_state = {"last_sub_genre": "Cosmic Horror", "last_setting": "Abandoned Asylum"}
        save_state(test_state, self.test_state_file)

        self.assertTrue(os.path.exists(self.test_state_file))
        with open(self.test_state_file, "r") as f:
            loaded_state = json.load(f)
        self.assertEqual(loaded_state, test_state)

    def test_generate_seed_unique_consecutive(self):
        # Initial generation
        sg1, set1 = generate_seed(self.test_state_file)
        self.assertIn(sg1, SUB_GENRES)
        self.assertIn(set1, SETTINGS)

        # Second generation, should not repeat
        sg2, set2 = generate_seed(self.test_state_file)
        self.assertNotEqual(sg1, sg2)
        self.assertNotEqual(set1, set2)
        self.assertIn(sg2, SUB_GENRES)
        self.assertIn(set2, SETTINGS)

if __name__ == '__main__':
    unittest.main()
