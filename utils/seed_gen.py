import json
import os
import random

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
    if not os.path.exists(state_file_path):
        return {}
    try:
        with open(state_file_path, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def save_state(state, state_file_path="utils/state.txt"):
    with open(state_file_path, "w") as f:
        json.dump(state, f)

def generate_seed(state_file_path="utils/state.txt"):
    previous_state = load_state(state_file_path)

    available_themes = [t for t in THEMES if t != previous_state.get("theme")]
    available_sub_genres = [sg for sg in SUB_GENRES if sg != previous_state.get("sub_genre")]
    available_settings = [s for s in SETTINGS if s != previous_state.get("setting")]

    if not available_themes: available_themes = THEMES
    if not available_sub_genres: available_sub_genres = SUB_GENRES
    if not available_settings: available_settings = SETTINGS

    new_theme = random.choice(available_themes)
    new_sub_genre = random.choice(available_sub_genres)
    new_setting = random.choice(available_settings)

    new_state = {
        "theme": new_theme,
        "sub_genre": new_sub_genre,
        "setting": new_setting
    }

    save_state(new_state, state_file_path)
    return new_state

if __name__ == "__main__":
    seed = generate_seed()
    print(f"Generated Seed:")
    print(f"Theme: {seed['theme']}")
    print(f"Sub-genre: {seed['sub_genre']}")
    print(f"Setting: {seed['setting']}")