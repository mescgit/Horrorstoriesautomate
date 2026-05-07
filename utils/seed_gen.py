import json
import random
import os

SUB_GENRES = [
    "Cosmic Horror", "Slasher", "Psychological Horror",
    "Folk Horror", "Found Footage", "Body Horror",
    "Gothic Horror", "Occult Horror"
]

THEMES = [
    "Isolation", "Curse", "Madness", "Transformation",
    "The Unknown", "Ritual", "Past Coming Back",
    "Technological Horror", "Nature's Revenge", "Doppelganger"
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
        json.dump(state, f)

def generate_seed(state_file_path="utils/state.txt"):
    state = load_state(state_file_path)

    # Filter out previous values to ensure uniqueness
    available_sub_genres = [sg for sg in SUB_GENRES if sg != state.get("sub_genre")]
    available_themes = [t for t in THEMES if t != state.get("theme")]
    available_settings = [s for s in SETTINGS if s != state.get("setting")]

    # If all options were somehow used (shouldn't happen with these list sizes), fallback to full list
    if not available_sub_genres:
        available_sub_genres = SUB_GENRES
    if not available_themes:
        available_themes = THEMES
    if not available_settings:
        available_settings = SETTINGS

    new_sub_genre = random.choice(available_sub_genres)
    new_theme = random.choice(available_themes)
    new_setting = random.choice(available_settings)

    new_state = {
        "sub_genre": new_sub_genre,
        "theme": new_theme,
        "setting": new_setting
    }

    save_state(new_state, state_file_path)

    print("Seed Generated:")
    print(f"Sub-genre: {new_sub_genre}")
    print(f"Theme: {new_theme}")
    print(f"Setting: {new_setting}")
    return new_state

if __name__ == "__main__":
    generate_seed()
