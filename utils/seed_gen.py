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

def load_state(state_file_path=None):
    if state_file_path is None:
        state_file_path = os.path.join(os.path.dirname(__file__), "state.txt")
    try:
        if not os.path.exists(state_file_path):
            return {}
        with open(state_file_path, "r") as f:
            content = f.read().strip()
            if not content:
                return {}
            return json.loads(content)
    except Exception:
        return {}

def save_state(state, state_file_path=None):
    if state_file_path is None:
        state_file_path = os.path.join(os.path.dirname(__file__), "state.txt")
    with open(state_file_path, "w") as f:
        json.dump(state, f, indent=4)

def generate_seed(state_file_path=None):
    prev_state = load_state(state_file_path)

    prev_theme = prev_state.get("theme")
    prev_setting = prev_state.get("setting")
    prev_sub_genre = prev_state.get("sub_genre")

    valid_sub_genres = [sg for sg in SUB_GENRES if sg != prev_sub_genre]
    valid_themes = [t for t in THEMES if t != prev_theme]
    valid_settings = [s for s in SETTINGS if s != prev_setting]

    if not valid_sub_genres: valid_sub_genres = SUB_GENRES
    if not valid_themes: valid_themes = THEMES
    if not valid_settings: valid_settings = SETTINGS

    new_sub_genre = random.choice(valid_sub_genres)
    new_theme = random.choice(valid_themes)
    new_setting = random.choice(valid_settings)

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
