import json
import random
import os

SUB_GENRES = ["Cosmic Horror", "Slasher", "Psychological Horror", "Folk Horror", "Found Footage", "Body Horror", "Gothic Horror", "Occult Horror"]
THEMES = ["Isolation", "Curse", "Madness", "Transformation", "The Unknown", "Ritual", "Past Coming Back", "Technological Horror", "Nature's Revenge", "Doppelganger"]
SETTINGS = ["Abandoned Asylum", "Remote Cabin", "Deep Forest", "Space Station", "Suburban House", "Old Lighthouse", "Underground Bunker", "High School", "Small Village", "Arctic Research Base"]

def _get_default_state_path():
    """Helper to resolve the default state.txt path relative to this script."""
    return os.path.join(os.path.dirname(__file__), 'state.txt')

def load_state(state_file_path=None):
    if state_file_path is None:
        state_file_path = _get_default_state_path()

    if not os.path.exists(state_file_path):
        return {}

    try:
        with open(state_file_path, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return {}

def save_state(state, state_file_path=None):
    if state_file_path is None:
        state_file_path = _get_default_state_path()

    with open(state_file_path, 'w') as f:
        json.dump(state, f)

def _get_new_random(options, previous):
    choices = [opt for opt in options if opt != previous]
    return random.choice(choices) if choices else random.choice(options)

def generate_seed(state_file_path=None):
    state = load_state(state_file_path)

    new_sub_genre = _get_new_random(SUB_GENRES, state.get("sub_genre"))
    new_theme = _get_new_random(THEMES, state.get("theme"))
    new_setting = _get_new_random(SETTINGS, state.get("setting"))

    new_state = {
        "sub_genre": new_sub_genre,
        "theme": new_theme,
        "setting": new_setting
    }

    save_state(new_state, state_file_path)
    return new_state

if __name__ == "__main__":
    seed = generate_seed()
    print(json.dumps(seed))
