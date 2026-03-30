import json
import random
import os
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
        script_dir = os.path.dirname(os.path.abspath(__file__))
        state_file_path = os.path.join(script_dir, "state.txt")

    if not os.path.exists(state_file_path):
        return {}

    try:
        with open(state_file_path, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return {}

def save_state(state, state_file_path=None):
    if state_file_path is None:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        state_file_path = os.path.join(script_dir, "state.txt")

    with open(state_file_path, 'w') as f:
        json.dump(state, f)

def generate_seed(state_file_path=None):
    state = load_state(state_file_path)

    prev_sub_genre = state.get('sub_genre')
    prev_theme = state.get('theme')
    prev_setting = state.get('setting')

    sub_genre = random.choice([sg for sg in SUB_GENRES if sg != prev_sub_genre])
    theme = random.choice([t for t in THEMES if t != prev_theme])
    setting = random.choice([s for s in SETTINGS if s != prev_setting])

    new_state = {
        'sub_genre': sub_genre,
        'theme': theme,
        'setting': setting
    }

    save_state(new_state, state_file_path)
    return new_state

if __name__ == "__main__":
    seed = generate_seed()
    print(json.dumps(seed, indent=2))
