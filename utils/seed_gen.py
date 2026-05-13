import json
import random
import os

THEMES = [
    "Isolation", "Curse", "Madness", "Transformation",
    "The Unknown", "Ritual", "Past Coming Back",
    "Technological Horror", "Nature's Revenge", "Doppelganger"
]

SUBGENRES = [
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
    try:
        if not os.path.exists(state_file_path):
            return {}
        with open(state_file_path, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def save_state(state, state_file_path="utils/state.txt"):
    os.makedirs(os.path.dirname(state_file_path), exist_ok=True)
    with open(state_file_path, "w") as f:
        json.dump(state, f)

def generate_seed(state_file_path="utils/state.txt"):
    prev_state = load_state(state_file_path)
    prev_theme = prev_state.get("theme")
    prev_subgenre = prev_state.get("subgenre")
    prev_setting = prev_state.get("setting")

    avail_themes = [t for t in THEMES if t != prev_theme]
    avail_subgenres = [s for s in SUBGENRES if s != prev_subgenre]
    avail_settings = [s for s in SETTINGS if s != prev_setting]

    theme = random.choice(avail_themes)
    subgenre = random.choice(avail_subgenres)
    setting = random.choice(avail_settings)

    new_state = {
        "theme": theme,
        "subgenre": subgenre,
        "setting": setting
    }

    save_state(new_state, state_file_path)
    return new_state

if __name__ == "__main__":
    seed = generate_seed()
    print("Generated Seed:")
    print(json.dumps(seed, indent=2))
