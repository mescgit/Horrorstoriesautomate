import json
import random
import os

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

    # Select random choices that are different from previous
    theme_choices = [t for t in THEMES if t != prev_theme]
    sub_genre_choices = [s for s in SUB_GENRES if s != prev_sub_genre]
    setting_choices = [s for s in SETTINGS if s != prev_setting]

    new_state = {
        "theme": random.choice(theme_choices),
        "sub_genre": random.choice(sub_genre_choices),
        "setting": random.choice(setting_choices)
    }

    save_state(new_state, state_file_path)
    return new_state

if __name__ == "__main__":
    seed = generate_seed()
    print("New Story Seed generated:")
    print(json.dumps(seed, indent=4))
