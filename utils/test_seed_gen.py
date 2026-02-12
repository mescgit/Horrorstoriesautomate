import unittest
import json
import os
import sys
from unittest.mock import patch, MagicMock

# Ensure we can import seed_gen
sys.path.append(os.path.dirname(__file__))

import seed_gen

class TestSeedGen(unittest.TestCase):

    def test_generate_seed_structure(self):
        """Test that the generated seed has the correct keys."""
        with patch('seed_gen.load_state', return_value={}), \
             patch('seed_gen.save_state'):
            seed = seed_gen.generate_seed()
            self.assertIn('sub_genre', seed)
            self.assertIn('theme', seed)
            self.assertIn('setting', seed)

    def test_generate_seed_values(self):
        """Test that the generated values are from the allowed lists."""
        with patch('seed_gen.load_state', return_value={}), \
             patch('seed_gen.save_state'):
            seed = seed_gen.generate_seed()
            self.assertIn(seed['sub_genre'], seed_gen.SUB_GENRES)
            self.assertIn(seed['theme'], seed_gen.THEMES)
            self.assertIn(seed['setting'], seed_gen.SETTINGS)

    def test_no_repetition(self):
        """Test that the generator avoids immediate repetition."""
        # Force a specific previous state
        initial_state = {
            'sub_genre': 'Cosmic Horror',
            'theme': 'Isolation',
            'setting': 'Abandoned Asylum'
        }

        with patch('seed_gen.load_state', return_value=initial_state), \
             patch('seed_gen.save_state') as mock_save:

            seed = seed_gen.generate_seed()

            # The logic in seed_gen.py ensures that ALL components are different from the previous state
            self.assertNotEqual(seed['sub_genre'], initial_state['sub_genre'])
            self.assertNotEqual(seed['theme'], initial_state['theme'])
            self.assertNotEqual(seed['setting'], initial_state['setting'])

            mock_save.assert_called_once()

    def test_state_persistence(self):
        """Test that state is saved correctly."""
        with patch('seed_gen.load_state', return_value={}), \
             patch('seed_gen.save_state') as mock_save:
            seed = seed_gen.generate_seed()
            mock_save.assert_called_once_with(seed)

if __name__ == '__main__':
    unittest.main()
