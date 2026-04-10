import unittest
import os
import json
import tempfile
from utils.seed_gen import load_state, save_state, generate_seed, SUB_GENRES, THEMES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.state_file_path = os.path.join(self.temp_dir.name, "state.txt")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_load_state_missing(self):
        state = load_state(self.state_file_path)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        test_state = {"sub_genre": "Slasher", "theme": "Curse", "setting": "Remote Cabin"}
        save_state(test_state, self.state_file_path)
        loaded_state = load_state(self.state_file_path)
        self.assertEqual(loaded_state, test_state)

    def test_generate_seed_first_run(self):
        seed = generate_seed(self.state_file_path)
        self.assertIn(seed["sub_genre"], SUB_GENRES)
        self.assertIn(seed["theme"], THEMES)
        self.assertIn(seed["setting"], SETTINGS)

        saved_state = load_state(self.state_file_path)
        self.assertEqual(seed, saved_state)

    def test_generate_seed_avoids_previous(self):
        prev_state = {
            "sub_genre": "Cosmic Horror",
            "theme": "Isolation",
            "setting": "Abandoned Asylum"
        }
        save_state(prev_state, self.state_file_path)

        seed = generate_seed(self.state_file_path)

        self.assertNotEqual(seed["sub_genre"], prev_state["sub_genre"])
        self.assertNotEqual(seed["theme"], prev_state["theme"])
        self.assertNotEqual(seed["setting"], prev_state["setting"])

if __name__ == "__main__":
    unittest.main()
