import os
import json
import random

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
    if not os.path.exists(state_file_path):
        return {}
    try:
        with open(state_file_path, "r") as f:
            return json.load(f)
    except Exception:
        return {}

def save_state(state, state_file_path=None):
    if state_file_path is None:
        state_file_path = os.path.join(os.path.dirname(__file__), "state.txt")
    with open(state_file_path, "w") as f:
        json.dump(state, f, indent=4)

def generate_seed(state_file_path=None):
    state = load_state(state_file_path)

    prev_sub_genre = state.get("sub_genre")
    prev_theme = state.get("theme")
    prev_setting = state.get("setting")

    sub_genre_choices = [sg for sg in SUB_GENRES if sg != prev_sub_genre]
    theme_choices = [t for t in THEMES if t != prev_theme]
    setting_choices = [s for s in SETTINGS if s != prev_setting]

    seed = {
        "sub_genre": random.choice(sub_genre_choices),
        "theme": random.choice(theme_choices),
        "setting": random.choice(setting_choices)
    }

    save_state(seed, state_file_path)
    return seed

if __name__ == "__main__":
    seed = generate_seed()
    print(json.dumps(seed, indent=4))
