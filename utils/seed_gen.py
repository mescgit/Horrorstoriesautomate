import json
import os
import random

SUB_GENRES = [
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
    """Loads the previous state to avoid repetition."""
    if os.path.exists(state_file_path):
        try:
            with open(state_file_path, "r") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return {}
    return {}

def save_state(state, state_file_path="utils/state.txt"):
    """Saves the current state."""
    # Ensure directory exists
    os.makedirs(os.path.dirname(os.path.abspath(state_file_path)), exist_ok=True)
    with open(state_file_path, "w") as f:
        json.dump(state, f, indent=4)

def generate_seed(state_file_path="utils/state.txt"):
    """Generates a new seed, ensuring it differs from the previous state."""
    prev_state = load_state(state_file_path)

    # Filter out previous values to ensure uniqueness from immediate previous run
    available_sub_genres = [sg for sg in SUB_GENRES if sg != prev_state.get("sub_genre")]
    available_themes = [t for t in THEMES if t != prev_state.get("theme")]
    available_settings = [s for s in SETTINGS if s != prev_state.get("setting")]

    # If somehow all options are exhausted (e.g. state has invalid value or list size 1), fallback to full list
    if not available_sub_genres: available_sub_genres = SUB_GENRES
    if not available_themes: available_themes = THEMES
    if not available_settings: available_settings = SETTINGS

    new_state = {
        "sub_genre": random.choice(available_sub_genres),
        "theme": random.choice(available_themes),
        "setting": random.choice(available_settings)
    }

    save_state(new_state, state_file_path)
    return new_state

if __name__ == "__main__":
    seed = generate_seed(os.path.join(os.path.dirname(__file__), "state.txt"))
    print(json.dumps(seed, indent=4))
