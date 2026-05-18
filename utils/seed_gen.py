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

    last_theme = state.get("last_theme")
    last_setting = state.get("last_setting")
    last_sub_genre = state.get("last_sub_genre")

    available_themes = [t for t in THEMES if t != last_theme]
    available_settings = [s for s in SETTINGS if s != last_setting]
    available_sub_genres = [g for g in SUB_GENRES if g != last_sub_genre]

    selected_theme = random.choice(available_themes)
    selected_setting = random.choice(available_settings)
    selected_sub_genre = random.choice(available_sub_genres)

    new_state = {
        "last_theme": selected_theme,
        "last_setting": selected_setting,
        "last_sub_genre": selected_sub_genre
    }
    save_state(new_state, state_file_path)

    return {
        "theme": selected_theme,
        "setting": selected_setting,
        "sub_genre": selected_sub_genre
    }

if __name__ == "__main__":
    seed = generate_seed()
    print("Generated Seed:")
    print(f"Theme: {seed['theme']}")
    print(f"Setting: {seed['setting']}")
    print(f"Sub-genre: {seed['sub_genre']}")
