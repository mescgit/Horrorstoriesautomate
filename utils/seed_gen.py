import json
import random
import os

# Constants defined in memory
SUB_GENRES = [
    "Cosmic Horror",
    "Slasher",
    "Psychological Horror",
    "Folk Horror",
    "Found Footage",
    "Body Horror",
    "Gothic Horror",
    "Occult Horror"
]

THEMES = [
    "Isolation",
    "Curse",
    "Madness",
    "Transformation",
    "The Unknown",
    "Ritual",
    "Past Coming Back",
    "Technological Horror",
    "Nature's Revenge",
    "Doppelganger"
]

SETTINGS = [
    "Abandoned Asylum",
    "Remote Cabin",
    "Deep Forest",
    "Space Station",
    "Suburban House",
    "Old Lighthouse",
    "Underground Bunker",
    "High School",
    "Small Village",
    "Arctic Research Base"
]

DEFAULT_STATE_FILE = os.path.join(os.path.dirname(__file__), 'state.txt')

def load_state(state_file_path=DEFAULT_STATE_FILE):
    """Loads the previous seed state from a JSON file."""
    if not os.path.exists(state_file_path):
        return {}
    try:
        with open(state_file_path, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def save_state(state, state_file_path=DEFAULT_STATE_FILE):
    """Saves the current seed state to a JSON file."""
    with open(state_file_path, 'w') as f:
        json.dump(state, f)

def generate_seed(state_file_path=DEFAULT_STATE_FILE):
    """Generates a new random seed, avoiding the previous run's parameters."""
    previous_state = load_state(state_file_path)

    previous_sub_genre = previous_state.get('sub_genre')
    previous_theme = previous_state.get('theme')
    previous_setting = previous_state.get('setting')

    # Select new parameters ensuring they don't match the previous ones
    sub_genre = random.choice([s for s in SUB_GENRES if s != previous_sub_genre])
    theme = random.choice([t for t in THEMES if t != previous_theme])
    setting = random.choice([s for s in SETTINGS if s != previous_setting])

    new_state = {
        'sub_genre': sub_genre,
        'theme': theme,
        'setting': setting
    }

    save_state(new_state, state_file_path)
    return new_state

if __name__ == "__main__":
    seed = generate_seed()
    print(json.dumps(seed, indent=4))
