import json
import os
import random
import time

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
        with open(state_file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return {}

def save_state(state, state_file_path="utils/state.txt"):
    with open(state_file_path, 'w', encoding='utf-8') as f:
        json.dump(state, f, indent=4)

def generate_seed(state_file_path="utils/state.txt"):
    random.seed(time.time())
    previous_state = load_state(state_file_path)

    # Filter out previous selections
    prev_sub_genre = previous_state.get("sub_genre")
    prev_theme = previous_state.get("theme")
    prev_setting = previous_state.get("setting")

    available_sub_genres = [sg for sg in SUB_GENRES if sg != prev_sub_genre]
    available_themes = [t for t in THEMES if t != prev_theme]
    available_settings = [s for s in SETTINGS if s != prev_setting]

    # Fallbacks in case lists are empty (e.g. if we only had 1 item in the list)
    if not available_sub_genres:
        available_sub_genres = SUB_GENRES
    if not available_themes:
        available_themes = THEMES
    if not available_settings:
        available_settings = SETTINGS

    new_state = {
        "sub_genre": random.choice(available_sub_genres),
        "theme": random.choice(available_themes),
        "setting": random.choice(available_settings)
    }

    save_state(new_state, state_file_path)
    return new_state

if __name__ == "__main__":
    seed = generate_seed()
    print("Generated Seed:")
    print(f"Sub-genre: {seed['sub_genre']}")
    print(f"Theme: {seed['theme']}")
    print(f"Setting: {seed['setting']}")
