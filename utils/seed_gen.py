import json
import random
import os
import sys

# Hardcoded lists based on memory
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
    """Loads the state from the JSON file. Returns empty dict if file not found or invalid."""
    if not os.path.exists(state_file_path):
        return {}

    try:
        with open(state_file_path, 'r') as f:
            content = f.read().strip()
            if not content:
                return {}
            return json.loads(content)
    except (json.JSONDecodeError, IOError):
        return {}

def save_state(state, state_file_path=DEFAULT_STATE_FILE):
    """Saves the state to the JSON file."""
    try:
        with open(state_file_path, 'w') as f:
            json.dump(state, f, indent=2)
    except IOError as e:
        print(f"Error saving state: {e}", file=sys.stderr)

def generate_seed(state_file_path=DEFAULT_STATE_FILE):
    """Generates a new seed ensuring it's different from the previous one."""
    current_state = load_state(state_file_path)

    # Get previous values to avoid
    prev_theme = current_state.get('theme')
    prev_sub_genre = current_state.get('sub_genre')
    prev_setting = current_state.get('setting')

    # Select new values ensuring they are different from previous
    # We loop until we get a different value. Given the list sizes, this is safe.

    new_theme = random.choice(THEMES)
    while new_theme == prev_theme and len(THEMES) > 1:
        new_theme = random.choice(THEMES)

    new_sub_genre = random.choice(SUB_GENRES)
    while new_sub_genre == prev_sub_genre and len(SUB_GENRES) > 1:
        new_sub_genre = random.choice(SUB_GENRES)

    new_setting = random.choice(SETTINGS)
    while new_setting == prev_setting and len(SETTINGS) > 1:
        new_setting = random.choice(SETTINGS)

    new_seed = {
        "theme": new_theme,
        "sub_genre": new_sub_genre,
        "setting": new_setting
    }

    # Update and save state
    save_state(new_seed, state_file_path)

    return new_seed

if __name__ == "__main__":
    seed = generate_seed()
    print(json.dumps(seed, indent=2))
