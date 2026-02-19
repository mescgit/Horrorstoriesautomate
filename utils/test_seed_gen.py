import unittest
import json
import os
import shutil
import tempfile
import sys

# Add the parent directory to sys.path to import seed_gen
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from utils import seed_gen

class TestSeedGen(unittest.TestCase):
    def setUp(self):
        # Create a temporary directory for the test
        self.test_dir = tempfile.mkdtemp()
        self.test_state_file = os.path.join(self.test_dir, "state.txt")

        # Reset seed_gen state for fresh start in each test
        # We don't need to manually reset the file, because we use a new temp dir each time
        pass

    def tearDown(self):
        shutil.rmtree(self.test_dir)

    def test_generate_seed_output(self):
        seed = seed_gen.generate_seed(self.test_state_file)
        self.assertIsInstance(seed, dict)
        self.assertIn("theme", seed)
        self.assertIn("sub_genre", seed)
        self.assertIn("setting", seed)
        self.assertTrue(seed["theme"] in seed_gen.THEMES)
        self.assertTrue(seed["sub_genre"] in seed_gen.SUB_GENRES)
        self.assertTrue(seed["setting"] in seed_gen.SETTINGS)

    def test_state_persistence(self):
        seed1 = seed_gen.generate_seed(self.test_state_file)

        # Verify state file content
        with open(self.test_state_file, "r") as f:
            state = json.load(f)
        self.assertEqual(state["last_seed"], seed1)

        seed2 = seed_gen.generate_seed(self.test_state_file)

        # Verify state file content updated
        with open(self.test_state_file, "r") as f:
            state = json.load(f)
        self.assertEqual(state["last_seed"], seed2)
        self.assertNotEqual(seed1, seed2)

    def test_no_repetition_logic(self):
        # Manually set the state
        theme = seed_gen.THEMES[0]
        sub_genre = seed_gen.SUB_GENRES[0]
        setting = seed_gen.SETTINGS[0]

        last_seed = {
            "theme": theme,
            "sub_genre": sub_genre,
            "setting": setting
        }

        # Save this state using the function with explicit path
        seed_gen.save_state({"last_seed": last_seed}, self.test_state_file)

        # Generate new seed multiple times to ensure it never matches ANY component
        new_seed = seed_gen.generate_seed(self.test_state_file)

        # Ensure no component is identical to the one we set
        self.assertNotEqual(new_seed["theme"], last_seed["theme"], "Theme matched previous run")
        self.assertNotEqual(new_seed["sub_genre"], last_seed["sub_genre"], "Sub-genre matched previous run")
        self.assertNotEqual(new_seed["setting"], last_seed["setting"], "Setting matched previous run")

if __name__ == '__main__':
    unittest.main()
