import json
import os
import random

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
    except Exception:
        return {}

def save_state(state, state_file_path="utils/state.txt"):
    with open(state_file_path, "w") as f:
        json.dump(state, f, indent=4)

def generate_seed(state_file_path="utils/state.txt"):
    state = load_state(state_file_path)

    # Filter out previous values to prevent consecutive repetitions
    prev_theme = state.get("theme")
    prev_setting = state.get("setting")
    prev_sub_genre = state.get("sub_genre")

    available_themes = [t for t in THEMES if t != prev_theme]
    available_settings = [s for s in SETTINGS if s != prev_setting]
    available_sub_genres = [sg for sg in SUB_GENRES if sg != prev_sub_genre]

    # If by any chance choices become empty (shouldn't happen with large lists), fallback to full list
    if not available_themes: available_themes = THEMES
    if not available_settings: available_settings = SETTINGS
    if not available_sub_genres: available_sub_genres = SUB_GENRES

    new_theme = random.choice(available_themes)
    new_setting = random.choice(available_settings)
    new_sub_genre = random.choice(available_sub_genres)

    new_state = {
        "theme": new_theme,
        "setting": new_setting,
        "sub_genre": new_sub_genre
    }

    save_state(new_state, state_file_path)
    return new_state

if __name__ == "__main__":
    # The default path relative to the script directory if run directly
    # Adjust path assuming script is run from project root, or we handle it based on where we run it
    script_dir = os.path.dirname(os.path.abspath(__file__))
    default_state_path = os.path.join(script_dir, "state.txt")

    seed = generate_seed(default_state_path)
    print(json.dumps(seed, indent=4))
