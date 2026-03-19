import json
import os
import random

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


def load_state(state_file_path=None):
    if state_file_path is None:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        state_file_path = os.path.join(script_dir, "state.txt")

    if not os.path.exists(state_file_path):
        return {}

    try:
        with open(state_file_path, "r") as f:
            return json.load(f)
    except Exception:
        return {}


def save_state(state, state_file_path=None):
    if state_file_path is None:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        state_file_path = os.path.join(script_dir, "state.txt")

    with open(state_file_path, "w") as f:
        json.dump(state, f)


def generate_seed(state_file_path=None):
    previous_state = load_state(state_file_path)

    available_sub_genres = [sg for sg in SUB_GENRES if sg != previous_state.get("sub_genre")]
    available_themes = [t for t in THEMES if t != previous_state.get("theme")]
    available_settings = [s for s in SETTINGS if s != previous_state.get("setting")]

    if not available_sub_genres:
        available_sub_genres = SUB_GENRES
    if not available_themes:
        available_themes = THEMES
    if not available_settings:
        available_settings = SETTINGS

    new_state = {
        "sub_genre": random.choice(available_sub_genres),
        "theme": random.choice(available_themes),
        "setting": random.choice(available_settings),
    }

    save_state(new_state, state_file_path)

    return new_state


if __name__ == "__main__":
    seed = generate_seed()
    print(json.dumps(seed))
