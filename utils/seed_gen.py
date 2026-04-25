import json
import random
import os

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

DEFAULT_STATE_FILE = "utils/state.txt"

def load_state(state_file_path=DEFAULT_STATE_FILE):
    """Loads the previous generation state from a JSON file."""
    if not os.path.exists(state_file_path):
        return {}
    try:
        with open(state_file_path, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def save_state(state, state_file_path=DEFAULT_STATE_FILE):
    """Saves the current generation state to a JSON file."""
    with open(state_file_path, "w") as f:
        json.dump(state, f, indent=4)

def generate_seed(state_file_path=DEFAULT_STATE_FILE):
    """Generates a new, unique seed comparing against previous state."""
    state = load_state(state_file_path)

    prev_sub_genre = state.get("sub_genre")
    prev_theme = state.get("theme")
    prev_setting = state.get("setting")

    # Generate new ones, ensuring they are different from previous
    available_sub_genres = [sg for sg in SUB_GENRES if sg != prev_sub_genre]
    available_themes = [t for t in THEMES if t != prev_theme]
    available_settings = [s for s in SETTINGS if s != prev_setting]

    new_sub_genre = random.choice(available_sub_genres)
    new_theme = random.choice(available_themes)
    new_setting = random.choice(available_settings)

    new_state = {
        "sub_genre": new_sub_genre,
        "theme": new_theme,
        "setting": new_setting
    }

    save_state(new_state, state_file_path)
    return new_state

if __name__ == "__main__":
    print(json.dumps(generate_seed(), indent=4))
