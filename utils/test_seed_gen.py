import unittest
import os
import json
import tempfile
from utils.seed_gen import load_state, save_state, generate_seed, SUB_GENRES, THEMES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.TemporaryDirectory()
        self.state_file_path = os.path.join(self.test_dir.name, "state.txt")

    def tearDown(self):
        self.test_dir.cleanup()

    def test_load_state_no_file(self):
        self.assertEqual(load_state(self.state_file_path), {})

    def test_save_and_load_state(self):
        test_state = {"sub_genre": "Slasher", "theme": "Curse", "setting": "Deep Forest"}
        save_state(test_state, self.state_file_path)

        loaded = load_state(self.state_file_path)
        self.assertEqual(test_state, loaded)

    def test_generate_seed_different_from_prev(self):
        test_state = {"sub_genre": "Slasher", "theme": "Curse", "setting": "Deep Forest"}
        save_state(test_state, self.state_file_path)

        new_seed = generate_seed(self.state_file_path)

        self.assertNotEqual(new_seed["sub_genre"], "Slasher")
        self.assertNotEqual(new_seed["theme"], "Curse")
        self.assertNotEqual(new_seed["setting"], "Deep Forest")

        self.assertIn(new_seed["sub_genre"], SUB_GENRES)
        self.assertIn(new_seed["theme"], THEMES)
        self.assertIn(new_seed["setting"], SETTINGS)

if __name__ == '__main__':
    unittest.main()
