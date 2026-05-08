import unittest
import os
import json
from seed_gen import load_state, save_state, generate_seed

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_state_file = "utils/test_state.txt"
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def tearDown(self):
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def test_load_state_empty(self):
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        test_state = {"theme": "Isolation", "sub_genre": "Slasher", "setting": "Remote Cabin"}
        save_state(test_state, self.test_state_file)
        state = load_state(self.test_state_file)
        self.assertEqual(state, test_state)

    def test_load_state_invalid_json(self):
        with open(self.test_state_file, "w") as f:
            f.write("invalid json")
        state = load_state(self.test_state_file)
        self.assertEqual(state, {})

    def test_generate_seed_first_run(self):
        state = generate_seed(self.test_state_file)
        self.assertIn(state["theme"], ["Isolation", "Curse", "Madness", "Transformation", "The Unknown", "Ritual", "Past Coming Back", "Technological Horror", "Nature's Revenge", "Doppelganger"])
        self.assertIn(state["sub_genre"], ["Cosmic Horror", "Slasher", "Psychological Horror", "Folk Horror", "Found Footage", "Body Horror", "Gothic Horror", "Occult Horror"])
        self.assertIn(state["setting"], ["Abandoned Asylum", "Remote Cabin", "Deep Forest", "Space Station", "Suburban House", "Old Lighthouse", "Underground Bunker", "High School", "Small Village", "Arctic Research Base"])

    def test_generate_seed_different_from_prev(self):
        test_state = {"theme": "Isolation", "sub_genre": "Slasher", "setting": "Remote Cabin"}
        save_state(test_state, self.test_state_file)
        new_state = generate_seed(self.test_state_file)
        self.assertNotEqual(new_state["theme"], "Isolation")
        self.assertNotEqual(new_state["sub_genre"], "Slasher")
        self.assertNotEqual(new_state["setting"], "Remote Cabin")

if __name__ == "__main__":
    unittest.main()
