import json
import random
import os

# Sub-genres list
SUB_GENRES = [
    "Cosmic Horror",
    "Slasher",
    "Psychological Horror",
    "Folk Horror",
    "Found Footage",
    "Body Horror",
    "Gothic Horror",
    "Occult Horror"
]

# Themes list
THEMES = [
    "Isolation",
    "Curse",
    "Madness",
    "Transformation",
    "The Unknown",
    "Ritual",
    "Past Coming Back",
    "Technological Horror",
    "Nature's Revenge",
    "Doppelganger"
]

# Settings list
SETTINGS = [
    "Abandoned Asylum",
    "Remote Cabin",
    "Deep Forest",
    "Space Station",
    "Suburban House",
    "Old Lighthouse",
    "Underground Bunker",
    "High School",
    "Small Village",
    "Arctic Research Base"
]

def get_state():
    """Reads the state from utils/state.txt."""
    filepath = os.path.join(os.path.dirname(__file__), "state.txt")
    if os.path.exists(filepath):
        try:
            with open(filepath, "r") as f:
                return json.load(f)
        except json.JSONDecodeError:
            pass
    return {}

def update_state(state):
    """Updates the state in utils/state.txt."""
    filepath = os.path.join(os.path.dirname(__file__), "state.txt")
    with open(filepath, "w") as f:
        json.dump(state, f)

def generate_seed():
    """Generates a random seed configuration ensuring no repetition."""
    state = get_state()

    # Get the last used seed parameters if available
    last_genre = state.get("sub_genre")
    last_theme = state.get("theme")
    last_setting = state.get("setting")

    # Filter out last used options
    available_genres = [g for g in SUB_GENRES if g != last_genre]
    available_themes = [t for t in THEMES if t != last_theme]
    available_settings = [s for s in SETTINGS if s != last_setting]

    # Randomly select new options
    new_genre = random.choice(available_genres)
    new_theme = random.choice(available_themes)
    new_setting = random.choice(available_settings)

    # Create the new seed dictionary
    new_seed = {
        "sub_genre": new_genre,
        "theme": new_theme,
        "setting": new_setting
    }

    # Update state
    update_state(new_seed)

    # Print the seed as JSON
    print(json.dumps(new_seed, indent=4))

if __name__ == "__main__":
    generate_seed()
