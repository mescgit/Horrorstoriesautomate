import json
import random
import os
import sys

# Constants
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

STATE_FILE = os.path.join(os.path.dirname(__file__), "state.txt")

def load_state(state_file_path=STATE_FILE):
    if os.path.exists(state_file_path):
        try:
            with open(state_file_path, "r") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return {}
    return {}

def save_state(state, state_file_path=STATE_FILE):
    with open(state_file_path, "w") as f:
        json.dump(state, f)

def generate_seed(state_file_path=STATE_FILE):
    state = load_state(state_file_path)
    last_seed = state.get("last_seed", {})

    while True:
        theme = random.choice(THEMES)
        sub_genre = random.choice(SUB_GENRES)
        setting = random.choice(SETTINGS)

        # Check if the generated seed matches any component of the last one
        if (theme == last_seed.get("theme") or
            sub_genre == last_seed.get("sub_genre") or
            setting == last_seed.get("setting")):
            continue

        break

    new_seed = {
        "theme": theme,
        "sub_genre": sub_genre,
        "setting": setting
    }

    state["last_seed"] = new_seed
    save_state(state, state_file_path)

    return new_seed

if __name__ == "__main__":
    seed = generate_seed()
    print(json.dumps(seed, indent=2))
