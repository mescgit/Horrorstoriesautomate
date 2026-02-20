import json
import random
import os
import sys

# Default state file path
DEFAULT_STATE_FILE = os.path.join(os.path.dirname(__file__), 'state.txt')

THEMES = [
    "Isolation", "Curse", "Madness", "Transformation", "The Unknown",
    "Ritual", "Past Coming Back", "Technological Horror", "Nature's Revenge", "Doppelganger"
]

SUB_GENRES = [
    "Cosmic Horror", "Slasher", "Psychological Horror", "Folk Horror",
    "Found Footage", "Body Horror", "Gothic Horror", "Occult Horror"
]

SETTINGS = [
    "Abandoned Asylum", "Remote Cabin", "Deep Forest", "Space Station",
    "Suburban House", "Old Lighthouse", "Underground Bunker", "High School",
    "Small Village", "Arctic Research Base"
]

def load_state(state_file_path=DEFAULT_STATE_FILE):
    if not os.path.exists(state_file_path):
        return {}
    try:
        with open(state_file_path, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def save_state(state, state_file_path=DEFAULT_STATE_FILE):
    with open(state_file_path, 'w') as f:
        json.dump(state, f)

def generate_seed(state_file_path=DEFAULT_STATE_FILE):
    state = load_state(state_file_path)
    last_theme = state.get('theme')
    last_sub_genre = state.get('sub_genre')
    last_setting = state.get('setting')

    # Filter out last used to avoid repetition
    available_themes = [t for t in THEMES if t != last_theme]
    available_sub_genres = [s for s in SUB_GENRES if s != last_sub_genre]
    available_settings = [s for s in SETTINGS if s != last_setting]

    # If lists are somehow empty, fall back to full list
    if not available_themes: available_themes = THEMES
    if not available_sub_genres: available_sub_genres = SUB_GENRES
    if not available_settings: available_settings = SETTINGS

    theme = random.choice(available_themes)
    sub_genre = random.choice(available_sub_genres)
    setting = random.choice(available_settings)

    new_state = {
        'theme': theme,
        'sub_genre': sub_genre,
        'setting': setting
    }
    save_state(new_state, state_file_path)

    # Output only the JSON to stdout so it can be parsed easily
    print(json.dumps(new_state))
    return new_state

if __name__ == "__main__":
    generate_seed()
