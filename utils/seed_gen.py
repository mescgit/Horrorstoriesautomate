import json
import os
import random

SUB_GENRES = [
    "Cosmic Horror", "Slasher", "Psychological Horror", "Folk Horror",
    "Found Footage", "Body Horror", "Gothic Horror", "Occult Horror"
]

THEMES = [
    "Isolation", "Curse", "Madness", "Transformation", "The Unknown",
    "Ritual", "Past Coming Back", "Technological Horror", "Nature's Revenge", "Doppelganger"
]

SETTINGS = [
    "Abandoned Asylum", "Remote Cabin", "Deep Forest", "Space Station",
    "Suburban House", "Old Lighthouse", "Underground Bunker", "High School",
    "Small Village", "Arctic Research Base"
]

def load_state(state_file_path="utils/state.txt"):
    if not os.path.exists(state_file_path):
        return {}
    try:
        with open(state_file_path, 'r') as f:
            return json.load(f)
    except Exception:
        return {}

def save_state(state, state_file_path="utils/state.txt"):
    with open(state_file_path, 'w') as f:
        json.dump(state, f)

def generate_seed(state_file_path="utils/state.txt"):
    state = load_state(state_file_path)

    prev_sub_genre = state.get("sub_genre")
    prev_theme = state.get("theme")
    prev_setting = state.get("setting")

    sub_genre_choices = [sg for sg in SUB_GENRES if sg != prev_sub_genre]
    theme_choices = [t for t in THEMES if t != prev_theme]
    setting_choices = [s for s in SETTINGS if s != prev_setting]

    new_sub_genre = random.choice(sub_genre_choices)
    new_theme = random.choice(theme_choices)
    new_setting = random.choice(setting_choices)

    new_state = {
        "sub_genre": new_sub_genre,
        "theme": new_theme,
        "setting": new_setting
    }

    save_state(new_state, state_file_path)

    return new_state

if __name__ == "__main__":
    seed = generate_seed()
    print("Generated Seed:")
    print(f"Sub-genre: {seed['sub_genre']}")
    print(f"Theme: {seed['theme']}")
    print(f"Setting: {seed['setting']}")
