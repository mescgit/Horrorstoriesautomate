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
    except json.JSONDecodeError:
        return {}


def save_state(state, state_file_path=None):
    if state_file_path is None:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        state_file_path = os.path.join(script_dir, "state.txt")
    with open(state_file_path, "w") as f:
        json.dump(state, f, indent=4)


def generate_seed(state_file_path=None):
    previous_state = load_state(state_file_path)

    # Make sure we generate different stuff than previous run
    def pick_new(options, prev_val):
        available = [opt for opt in options if opt != prev_val]
        if not available:
            available = options
        return random.choice(available)

    new_sub_genre = pick_new(SUB_GENRES, previous_state.get("sub_genre"))
    new_theme = pick_new(THEMES, previous_state.get("theme"))
    new_setting = pick_new(SETTINGS, previous_state.get("setting"))

    new_state = {
        "sub_genre": new_sub_genre,
        "theme": new_theme,
        "setting": new_setting,
    }

    save_state(new_state, state_file_path)
    return new_state


if __name__ == "__main__":
    seed = generate_seed()
    print(json.dumps(seed, indent=4))
