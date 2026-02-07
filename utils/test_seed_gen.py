import unittest
import os
import json
import seed_gen

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_state_file = os.path.join(os.path.dirname(__file__), 'test_state.txt')
        seed_gen.STATE_FILE = self.test_state_file
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def tearDown(self):
        if os.path.exists(self.test_state_file):
            os.remove(self.test_state_file)

    def test_load_state_empty(self):
        state = seed_gen.load_state()
        self.assertEqual(state, {"last_sub_genre": None, "last_theme": None, "last_setting": None})

    def test_save_state(self):
        state = {"last_sub_genre": "Cosmic Horror", "last_theme": "Isolation", "last_setting": "Space Station"}
        seed_gen.save_state(state)
        loaded_state = seed_gen.load_state()
        self.assertEqual(state, loaded_state)

    def test_rotation(self):
        # First run
        seed_gen.main()
        state1 = seed_gen.load_state()

        # Second run
        seed_gen.main()
        state2 = seed_gen.load_state()

        self.assertNotEqual(state1["last_sub_genre"], state2["last_sub_genre"])
        self.assertNotEqual(state1["last_theme"], state2["last_theme"])
        self.assertNotEqual(state1["last_setting"], state2["last_setting"])

if __name__ == '__main__':
    unittest.main()
