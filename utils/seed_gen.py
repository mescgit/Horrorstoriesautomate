import json
import os
import random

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

def load_state(state_file_path=None):
    if state_file_path is None:
        state_file_path = os.path.join(os.path.dirname(__file__), "state.txt")

    if not os.path.exists(state_file_path):
        return {}

    try:
        with open(state_file_path, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return {}

def save_state(state, state_file_path=None):
    if state_file_path is None:
        state_file_path = os.path.join(os.path.dirname(__file__), "state.txt")

    with open(state_file_path, "w") as f:
        json.dump(state, f, indent=4)

def generate_seed(state_file_path=None):
    prev_state = load_state(state_file_path)

    prev_theme = prev_state.get("theme")
    prev_sub_genre = prev_state.get("sub_genre")
    prev_setting = prev_state.get("setting")

    theme = random.choice([t for t in THEMES if t != prev_theme])
    sub_genre = random.choice([s for s in SUB_GENRES if s != prev_sub_genre])
    setting = random.choice([s for s in SETTINGS if s != prev_setting])

    new_state = {
        "theme": theme,
        "sub_genre": sub_genre,
        "setting": setting,
    }

    save_state(new_state, state_file_path)
    return new_state

if __name__ == "__main__":
    seed = generate_seed()
    print(json.dumps(seed, indent=4))
