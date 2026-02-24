import unittest
import os
import json
import tempfile
from utils import seed_gen

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.TemporaryDirectory()
        self.state_file = os.path.join(self.test_dir.name, "test_state.txt")

    def tearDown(self):
        self.test_dir.cleanup()

    def test_load_state_missing(self):
        state = seed_gen.load_state(self.state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        test_state = {"theme": "test_theme", "setting": "test_setting", "sub_genre": "test_genre"}
        seed_gen.save_state(test_state, self.state_file)
        loaded_state = seed_gen.load_state(self.state_file)
        self.assertEqual(loaded_state, test_state)

    def test_generate_seed_creates_state(self):
        seed = seed_gen.generate_seed(self.state_file)
        self.assertIn(seed["theme"], seed_gen.THEMES)
        self.assertIn(seed["sub_genre"], seed_gen.SUB_GENRES)
        self.assertIn(seed["setting"], seed_gen.SETTINGS)
        self.assertTrue(os.path.exists(self.state_file))

    def test_no_repetition(self):
        # Force a specific state
        initial_state = {
            "theme": seed_gen.THEMES[0],
            "sub_genre": seed_gen.SUB_GENRES[0],
            "setting": seed_gen.SETTINGS[0]
        }
        seed_gen.save_state(initial_state, self.state_file)

        # Generate new seed
        new_seed = seed_gen.generate_seed(self.state_file)

        self.assertNotEqual(new_seed["theme"], initial_state["theme"])
        self.assertNotEqual(new_seed["sub_genre"], initial_state["sub_genre"])
        self.assertNotEqual(new_seed["setting"], initial_state["setting"])

if __name__ == '__main__':
    unittest.main()
