import json
import random
import os
import sys

# Constants
SUB_GENRES = [
    "Cosmic Horror", "Slasher", "Psychological Horror", "Folk Horror",
    "Found Footage", "Body Horror", "Gothic Horror", "Occult Horror"
]

THEMES = [
    "Isolation", "Curse", "Madness", "Transformation", "The Unknown",
    "Ritual", "Past Coming Back", "Technological Horror", "Nature's Revenge",
    "Doppelganger"
]

SETTINGS = [
    "Abandoned Asylum", "Remote Cabin", "Deep Forest", "Space Station",
    "Suburban House", "Old Lighthouse", "Underground Bunker", "High School",
    "Small Village", "Arctic Research Base"
]

STATE_FILE = os.path.join(os.path.dirname(__file__), "state.txt")

def load_state(filepath=STATE_FILE):
    if not os.path.exists(filepath):
        return {}
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def save_state(state, filepath=STATE_FILE):
    with open(filepath, 'w') as f:
        json.dump(state, f, indent=4)

def generate_seed(state_file_path=STATE_FILE):
    state = load_state(state_file_path)

    last_sub_genre = state.get("sub_genre")
    last_theme = state.get("theme")
    last_setting = state.get("setting")

    # Filter out last used options to ensure uniqueness
    available_sub_genres = [x for x in SUB_GENRES if x != last_sub_genre]
    available_themes = [x for x in THEMES if x != last_theme]
    available_settings = [x for x in SETTINGS if x != last_setting]

    # In case the lists only had 1 item (unlikely here but good practice), fallback to full list
    if not available_sub_genres: available_sub_genres = SUB_GENRES
    if not available_themes: available_themes = THEMES
    if not available_settings: available_settings = SETTINGS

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
    seed = generate_seed()
    print(json.dumps(seed, indent=4))
