import json
import os
import random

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

def load_state(state_file_path="utils/state.txt"):
    if not os.path.exists(state_file_path):
        return {}
    try:
        with open(state_file_path, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def save_state(state, state_file_path="utils/state.txt"):
    with open(state_file_path, "w") as f:
        json.dump(state, f, indent=4)

def generate_seed(state_file_path="utils/state.txt"):
    state = load_state(state_file_path)
    prev_theme = state.get("theme")
    prev_sub_genre = state.get("sub_genre")
    prev_setting = state.get("setting")

    valid_themes = [t for t in THEMES if t != prev_theme]
    valid_sub_genres = [sg for sg in SUB_GENRES if sg != prev_sub_genre]
    valid_settings = [s for s in SETTINGS if s != prev_setting]

    theme = random.choice(valid_themes) if valid_themes else random.choice(THEMES)
    sub_genre = random.choice(valid_sub_genres) if valid_sub_genres else random.choice(SUB_GENRES)
    setting = random.choice(valid_settings) if valid_settings else random.choice(SETTINGS)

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
    print(json.dumps(seed, indent=4))
