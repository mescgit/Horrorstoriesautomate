import json
import random
import os

THEMES = [
    "Isolation", "Curse", "Madness", "Transformation",
    "The Unknown", "Ritual", "Past Coming Back",
    "Technological Horror", "Nature's Revenge", "Doppelganger"
]

SUB_GENRES = [
    "Cosmic Horror", "Slasher", "Psychological Horror",
    "Folk Horror", "Found Footage", "Body Horror",
    "Gothic Horror", "Occult Horror"
]

SETTINGS = [
    "Abandoned Asylum", "Remote Cabin", "Deep Forest",
    "Space Station", "Suburban House", "Old Lighthouse",
    "Underground Bunker", "High School", "Small Village",
    "Arctic Research Base"
]

DEFAULT_STATE_PATH = "utils/state.txt"

def load_state(state_file_path=DEFAULT_STATE_PATH):
    if not os.path.exists(state_file_path):
        return {}
    try:
        with open(state_file_path, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def save_state(state, state_file_path=DEFAULT_STATE_PATH):
    with open(state_file_path, 'w') as f:
        json.dump(state, f)

def generate_seed(state_file_path=DEFAULT_STATE_PATH):
    state = load_state(state_file_path)

    last_theme = state.get("theme")
    last_sub_genre = state.get("sub_genre")
    last_setting = state.get("setting")

    available_themes = [t for t in THEMES if t != last_theme]
    available_sub_genres = [g for g in SUB_GENRES if g != last_sub_genre]
    available_settings = [s for s in SETTINGS if s != last_setting]

    theme = random.choice(available_themes)
    sub_genre = random.choice(available_sub_genres)
    setting = random.choice(available_settings)

    new_state = {
        "theme": theme,
        "sub_genre": sub_genre,
        "setting": setting
    }

    save_state(new_state, state_file_path)
    return new_state

if __name__ == "__main__":
    seed = generate_seed()
    print(f"Generated Seed: {seed}")
