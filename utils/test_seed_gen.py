import json
import os
import tempfile
import unittest

from utils.seed_gen import load_state, save_state, generate_seed, SUB_GENRES, THEMES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.state_file = os.path.join(self.temp_dir.name, "state.txt")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_load_state_missing(self):
        state = load_state(self.state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        state = {"sub_genre": "Cosmic Horror", "theme": "Isolation", "setting": "Space Station"}
        save_state(state, self.state_file)
        loaded = load_state(self.state_file)
        self.assertEqual(state, loaded)

    def test_generate_seed(self):
        seed = generate_seed(self.state_file)
        self.assertIn(seed["sub_genre"], SUB_GENRES)
        self.assertIn(seed["theme"], THEMES)
        self.assertIn(seed["setting"], SETTINGS)

    def test_generate_seed_different_from_prev(self):
        state = {"sub_genre": "Cosmic Horror", "theme": "Isolation", "setting": "Space Station"}
        save_state(state, self.state_file)
        seed = generate_seed(self.state_file)
        self.assertNotEqual(seed["sub_genre"], "Cosmic Horror")
        self.assertNotEqual(seed["theme"], "Isolation")
        self.assertNotEqual(seed["setting"], "Space Station")

if __name__ == '__main__':
    unittest.main()
