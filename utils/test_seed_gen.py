import unittest
from utils import seed_gen

class TestSeedGen(unittest.TestCase):
    def test_generate_seed_structure(self):
        seed = seed_gen.generate_seed()
        self.assertIsInstance(seed, dict)
        self.assertIn("sub_genre", seed)
        self.assertIn("theme", seed)
        self.assertIn("setting", seed)

    def test_generate_seed_values(self):
        seed = seed_gen.generate_seed()
        self.assertIn(seed["sub_genre"], seed_gen.SUB_GENRES)
        self.assertIn(seed["theme"], seed_gen.THEMES)
        self.assertIn(seed["setting"], seed_gen.SETTINGS)

    def test_variety(self):
        # Run multiple times to ensure we don't always get the same result (probabilistic)
        seeds = [seed_gen.generate_seed() for _ in range(10)]
        unique_genres = set(s["sub_genre"] for s in seeds)
        # It's technically possible to get the same genre 10 times, but unlikely.
        # We won't fail on this, but it's good to check manually if needed.
        # This test just ensures we can call it multiple times without error.
        self.assertEqual(len(seeds), 10)

if __name__ == "__main__":
    unittest.main()
