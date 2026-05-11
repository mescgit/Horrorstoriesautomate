import json
import random
import os

SUBGENRES = [
    "Cosmic Horror", "Slasher", "Psychological Horror", "Folk Horror",
    "Found Footage", "Body Horror", "Gothic Horror", "Occult Horror"
]

THEMES = [
    "Isolation", "Curse", "Madness", "Transformation", "The Unknown",
    "Ritual", "Past Coming Back", "Technological Horror", "Nature's Revenge",
    "Doppelganger"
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
        with open(state_file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def save_state(state, state_file_path="utils/state.txt"):
    with open(state_file_path, "w", encoding="utf-8") as f:
        json.dump(state, f)

def generate_seed(state_file_path="utils/state.txt"):
    state = load_state(state_file_path)

    prev_subgenre = state.get("subgenre")
    prev_theme = state.get("theme")
    prev_setting = state.get("setting")

    available_subgenres = [s for s in SUBGENRES if s != prev_subgenre]
    available_themes = [t for t in THEMES if t != prev_theme]
    available_settings = [s for s in SETTINGS if s != prev_setting]

    new_subgenre = random.choice(available_subgenres)
    new_theme = random.choice(available_themes)
    new_setting = random.choice(available_settings)

    new_state = {
        "subgenre": new_subgenre,
        "theme": new_theme,
        "setting": new_setting
    }

    save_state(new_state, state_file_path)
    return new_state

if __name__ == "__main__":
    seed = generate_seed()
    print("Generated Seed:")
    print(f"Subgenre: {seed['subgenre']}")
    print(f"Theme: {seed['theme']}")
    print(f"Setting: {seed['setting']}")
