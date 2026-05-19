import json
import random
import os

THEMES = [
    "Isolation", "Curse", "Madness", "Transformation", "The Unknown",
    "Ritual", "Past Coming Back", "Technological Horror", "Nature's Revenge", "Doppelganger"
]

SUBGENRES = [
    "Cosmic Horror", "Slasher", "Psychological Horror", "Folk Horror",
    "Found Footage", "Body Horror", "Gothic Horror", "Occult Horror"
]

SETTINGS = [
    "Abandoned Asylum", "Remote Cabin", "Deep Forest", "Space Station",
    "Suburban House", "Old Lighthouse", "Underground Bunker", "High School",
    "Small Village", "Arctic Research Base"
]

DEFAULT_STATE_FILE = "utils/state.txt"

def load_state(state_file_path=DEFAULT_STATE_FILE):
    """Loads the state from a JSON file."""
    if not os.path.exists(state_file_path):
        return {}
    try:
        with open(state_file_path, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def save_state(state, state_file_path=DEFAULT_STATE_FILE):
    """Saves the state to a JSON file."""
    with open(state_file_path, "w") as f:
        json.dump(state, f, indent=4)

def generate_seed(state_file_path=DEFAULT_STATE_FILE):
    """Generates a random seed for a story."""
    state = load_state(state_file_path)

    last_theme = state.get("last_theme")
    last_subgenre = state.get("last_subgenre")
    last_setting = state.get("last_setting")

    available_themes = [t for t in THEMES if t != last_theme]
    available_subgenres = [s for s in SUBGENRES if s != last_subgenre]
    available_settings = [s for s in SETTINGS if s != last_setting]

    theme = random.choice(available_themes)
    subgenre = random.choice(available_subgenres)
    setting = random.choice(available_settings)

    new_state = {
        "last_theme": theme,
        "last_subgenre": subgenre,
        "last_setting": setting
    }

    save_state(new_state, state_file_path)

    return new_state

if __name__ == "__main__":
    seed = generate_seed()
    print("Generated Seed:")
    print(f"Theme: {seed['last_theme']}")
    print(f"Sub-genre: {seed['last_subgenre']}")
    print(f"Setting: {seed['last_setting']}")
