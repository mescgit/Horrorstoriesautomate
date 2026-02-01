import unittest
from utils.seed_gen import generate_seed

class TestSeedGen(unittest.TestCase):
    def test_generate_seed_structure(self):
        seed = generate_seed()
        self.assertIsInstance(seed, dict)
        self.assertIn("timestamp", seed)
        self.assertIn("sub_genre", seed)
        self.assertIn("theme", seed)
        self.assertIn("setting", seed)
        self.assertIsInstance(seed["timestamp"], int)
        self.assertIsInstance(seed["sub_genre"], str)
        self.assertIsInstance(seed["theme"], str)
        self.assertIsInstance(seed["setting"], str)

    def test_generate_seed_values(self):
        seed = generate_seed()
        sub_genres = ["Cosmic Horror", "Slasher", "Psychological", "Folk Horror", "Found Footage"]
        themes = ["Isolation", "Madness", "Transformation", "The Unknown", "Curse", "Revenge", "Survival", "Loss"]
        settings = ["Abandoned Hospital", "Deep Forest", "Remote Cabin", "Old Lighthouse", "Suburban House", "Subway Station", "Arctic Research Base", "Desert Highway"]

        self.assertIn(seed["sub_genre"], sub_genres)
        self.assertIn(seed["theme"], themes)
        self.assertIn(seed["setting"], settings)

if __name__ == "__main__":
    unittest.main()
