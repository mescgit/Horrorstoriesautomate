import json
import os
import random
import sys

SUB_GENRES = [
    "Cosmic Horror",
    "Slasher",
    "Psychological Horror",
    "Folk Horror",
    "Found Footage",
    "Body Horror",
    "Gothic Horror",
    "Occult Horror",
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
    "Doppelganger",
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
    "Arctic Research Base",
]

def get_default_state_path():
    return os.path.join(os.path.dirname(__file__), "state.txt")

def load_state(state_file_path=None):
    if state_file_path is None:
        state_file_path = get_default_state_path()

    if not os.path.exists(state_file_path):
        return {}

    try:
        with open(state_file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return {}

def save_state(state, state_file_path=None):
    if state_file_path is None:
        state_file_path = get_default_state_path()

    with open(state_file_path, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)

def generate_seed(state_file_path=None):
    if state_file_path is None:
        state_file_path = get_default_state_path()

    previous_state = load_state(state_file_path)

    prev_sub_genre = previous_state.get("sub_genre")
    prev_theme = previous_state.get("theme")
    prev_setting = previous_state.get("setting")

    available_sub_genres = [g for g in SUB_GENRES if g != prev_sub_genre]
    available_themes = [t for t in THEMES if t != prev_theme]
    available_settings = [s for s in SETTINGS if s != prev_setting]

    new_seed = {
        "sub_genre": random.choice(available_sub_genres),
        "theme": random.choice(available_themes),
        "setting": random.choice(available_settings),
    }

    save_state(new_seed, state_file_path)
    return new_seed

if __name__ == "__main__":
    seed = generate_seed()
    print(json.dumps(seed, indent=2))
