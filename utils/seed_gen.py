import json
import random
import os
import sys

SUB_GENRES = [
    "Cosmic Horror",
    "Slasher",
    "Psychological Horror",
    "Folk Horror",
    "Found Footage",
    "Body Horror",
    "Gothic Horror",
    "Occult Horror",
]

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
    "Doppelganger",
]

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
    "Arctic Research Base",
]

DEFAULT_STATE_FILE = os.path.join(os.path.dirname(__file__), "state.txt")


def load_state(state_file_path=DEFAULT_STATE_FILE):
    """Loads the previous run's configuration from a JSON file."""
    if not os.path.exists(state_file_path):
        return {}
    try:
        with open(state_file_path, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return {}


def save_state(state_file_path, data):
    """Saves the current run's configuration to a JSON file."""
    with open(state_file_path, "w") as f:
        json.dump(data, f, indent=4)


def generate_seed(state_file_path=DEFAULT_STATE_FILE):
    """Generates a new seed configuration, ensuring it differs from the previous run."""
    previous_state = load_state(state_file_path)

    def get_new_choice(options, previous_value):
        choice = random.choice(options)
        # If there's only one option, we can't avoid repetition
        if len(options) > 1:
            while choice == previous_value:
                choice = random.choice(options)
        return choice

    new_sub_genre = get_new_choice(SUB_GENRES, previous_state.get("sub_genre"))
    new_theme = get_new_choice(THEMES, previous_state.get("theme"))
    new_setting = get_new_choice(SETTINGS, previous_state.get("setting"))

    new_state = {
        "sub_genre": new_sub_genre,
        "theme": new_theme,
        "setting": new_setting,
    }

    save_state(state_file_path, new_state)
    return new_state


if __name__ == "__main__":
    seed = generate_seed()
    print(json.dumps(seed, indent=4))
