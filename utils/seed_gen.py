import json
import random
import os
import sys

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

DEFAULT_STATE_FILE = os.path.join(os.path.dirname(__file__), "state.txt")

def load_state(state_file_path=DEFAULT_STATE_FILE):
    """Loads the last used seed configuration from the state file."""
    if not os.path.exists(state_file_path):
        return {}
    try:
        with open(state_file_path, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return {}

def save_state(state, state_file_path=DEFAULT_STATE_FILE):
    """Saves the current seed configuration to the state file."""
    try:
        with open(state_file_path, "w") as f:
            json.dump(state, f)
    except IOError as e:
        print(f"Error saving state: {e}", file=sys.stderr)

def generate_seed(state_file_path=DEFAULT_STATE_FILE):
    """Generates a new unique seed configuration."""
    last_state = load_state(state_file_path)

    # Filter out last used options to avoid consecutive repetition
    available_themes = [t for t in THEMES if t != last_state.get("theme")]
    available_sub_genres = [s for s in SUB_GENRES if s != last_state.get("sub_genre")]
    available_settings = [s for s in SETTINGS if s != last_state.get("setting")]

    # If for some reason the filtered list is empty (shouldn't happen with >1 options), fallback to full list
    if not available_themes: available_themes = THEMES
    if not available_sub_genres: available_sub_genres = SUB_GENRES
    if not available_settings: available_settings = SETTINGS

    new_seed = {
        "theme": random.choice(available_themes),
        "sub_genre": random.choice(available_sub_genres),
        "setting": random.choice(available_settings)
    }

    save_state(new_seed, state_file_path)
    return new_seed

if __name__ == "__main__":
    seed = generate_seed()
    print(json.dumps(seed))
