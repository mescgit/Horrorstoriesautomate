import json
import os
import random

SUB_GENRES = [
    "Cosmic Horror", "Slasher", "Psychological Horror", "Folk Horror",
    "Found Footage", "Body Horror", "Gothic Horror", "Occult Horror"
]

THEMES = [
    "Isolation", "Curse", "Madness", "Transformation", "The Unknown",
    "Ritual", "Past Coming Back", "Technological Horror", "Nature's Revenge", "Doppelganger"
]

SETTINGS = [
    "Abandoned Asylum", "Remote Cabin", "Deep Forest", "Space Station",
    "Suburban House", "Old Lighthouse", "Underground Bunker", "High School",
    "Small Village", "Arctic Research Base"
]

def load_state(state_file_path="utils/state.txt"):
    """Loads the previous state from the given file."""
    if not os.path.exists(state_file_path):
        return {}
    try:
        with open(state_file_path, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return {}

def save_state(state, state_file_path="utils/state.txt"):
    """Saves the current state to the given file."""
    try:
        os.makedirs(os.path.dirname(state_file_path), exist_ok=True)
        with open(state_file_path, "w") as f:
            json.dump(state, f, indent=4)
    except IOError as e:
        print(f"Error saving state: {e}")

def generate_seed(state_file_path=None):
    """Generates a new seed ensuring it differs from the previous one."""
    if state_file_path is None:
        # Default to utils/state.txt relative to the script's directory location
        state_file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "state.txt")

    prev_state = load_state(state_file_path)

    new_sub_genre = random.choice(SUB_GENRES)
    while new_sub_genre == prev_state.get("sub_genre"):
        new_sub_genre = random.choice(SUB_GENRES)

    new_theme = random.choice(THEMES)
    while new_theme == prev_state.get("theme"):
        new_theme = random.choice(THEMES)

    new_setting = random.choice(SETTINGS)
    while new_setting == prev_state.get("setting"):
        new_setting = random.choice(SETTINGS)

    new_state = {
        "sub_genre": new_sub_genre,
        "theme": new_theme,
        "setting": new_setting
    }

    save_state(new_state, state_file_path)
    return new_state

if __name__ == "__main__":
    seed = generate_seed()
    print(json.dumps(seed, indent=4))
