import unittest
import os
import json
import tempfile
from utils.seed_gen import load_state, save_state, generate_seed, THEMES, SUB_GENRES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.TemporaryDirectory()
        self.state_file_path = os.path.join(self.test_dir.name, "test_state.txt")

    def tearDown(self):
        self.test_dir.cleanup()

    def test_load_state_empty(self):
        state = load_state(self.state_file_path)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        test_state = {"theme": "Isolation", "sub_genre": "Cosmic Horror", "setting": "Space Station"}
        save_state(test_state, self.state_file_path)
        loaded_state = load_state(self.state_file_path)
        self.assertEqual(loaded_state, test_state)

    def test_generate_seed_unique(self):
        initial_state = {"theme": "Isolation", "sub_genre": "Cosmic Horror", "setting": "Space Station"}
        save_state(initial_state, self.state_file_path)

        new_seed = generate_seed(self.state_file_path)

        self.assertNotEqual(new_seed.get("theme"), initial_state.get("theme"))
        self.assertNotEqual(new_seed.get("sub_genre"), initial_state.get("sub_genre"))
        self.assertNotEqual(new_seed.get("setting"), initial_state.get("setting"))

        self.assertIn(new_seed.get("theme"), THEMES)
        self.assertIn(new_seed.get("sub_genre"), SUB_GENRES)
        self.assertIn(new_seed.get("setting"), SETTINGS)

if __name__ == '__main__':
    unittest.main()
