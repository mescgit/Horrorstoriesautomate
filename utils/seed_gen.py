import json
import random
import os

THEMES = [
    "Isolation", "Curse", "Madness", "Transformation", "The Unknown",
    "Ritual", "Past Coming Back", "Technological Horror", "Nature's Revenge",
    "Doppelganger"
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

def load_state(state_file_path="utils/state.txt"):
    try:
        with open(state_file_path, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_state(state, state_file_path="utils/state.txt"):
    with open(state_file_path, "w") as f:
        json.dump(state, f, indent=4)

def generate_seed(state_file_path="utils/state.txt"):
    previous_state = load_state(state_file_path)

    theme = random.choice([t for t in THEMES if t != previous_state.get("theme")])
    sub_genre = random.choice([s for s in SUB_GENRES if s != previous_state.get("sub_genre")])
    setting = random.choice([s for s in SETTINGS if s != previous_state.get("setting")])

    new_state = {
        "theme": theme,
        "sub_genre": sub_genre,
        "setting": setting
    }

    save_state(new_state, state_file_path)
    return new_state

if __name__ == "__main__":
    seed = generate_seed()
    print("Generated Seed:")
    print(f"Theme: {seed['theme']}")
    print(f"Sub-genre: {seed['sub_genre']}")
    print(f"Setting: {seed['setting']}")
