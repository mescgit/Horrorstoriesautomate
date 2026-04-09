import unittest
import os
import json
import tempfile
from utils.seed_gen import load_state, save_state, generate_seed, SUB_GENRES, THEMES, SETTINGS

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.state_file = os.path.join(self.temp_dir.name, "state.txt")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_load_state_empty(self):
        state = load_state(self.state_file)
        self.assertEqual(state, {})

    def test_save_and_load_state(self):
        test_state = {"sub_genre": "Slasher", "theme": "Isolation", "setting": "Deep Forest"}
        save_state(test_state, self.state_file)

        loaded_state = load_state(self.state_file)
        self.assertEqual(loaded_state, test_state)

    def test_generate_seed_first_run(self):
        seed = generate_seed(self.state_file)
        self.assertIn(seed["sub_genre"], SUB_GENRES)
        self.assertIn(seed["theme"], THEMES)
        self.assertIn(seed["setting"], SETTINGS)

        # Verify it was saved
        saved_state = load_state(self.state_file)
        self.assertEqual(seed, saved_state)

    def test_generate_seed_subsequent_run(self):
        initial_state = {"sub_genre": "Cosmic Horror", "theme": "Curse", "setting": "Abandoned Asylum"}
        save_state(initial_state, self.state_file)

        new_seed = generate_seed(self.state_file)
        self.assertNotEqual(new_seed["sub_genre"], "Cosmic Horror")
        self.assertNotEqual(new_seed["theme"], "Curse")
        self.assertNotEqual(new_seed["setting"], "Abandoned Asylum")

if __name__ == '__main__':
    unittest.main()
