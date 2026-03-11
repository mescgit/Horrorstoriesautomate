import json
import os
import random

# Constants for Horror Generation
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

def load_state(state_file_path='state.txt'):
    """Loads the previous state from a JSON file."""
    # Resolve the path relative to this script by default if it's just a filename
    if not os.path.isabs(state_file_path) and state_file_path == 'state.txt':
        script_dir = os.path.dirname(os.path.abspath(__file__))
        state_file_path = os.path.join(script_dir, state_file_path)

    try:
        with open(state_file_path, 'r') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_state(state, state_file_path='state.txt'):
    """Saves the current state to a JSON file."""
    if not os.path.isabs(state_file_path) and state_file_path == 'state.txt':
        script_dir = os.path.dirname(os.path.abspath(__file__))
        state_file_path = os.path.join(script_dir, state_file_path)

    with open(state_file_path, 'w') as f:
        json.dump(state, f)

def generate_seed(state_file_path='state.txt'):
    """Generates a new unique seed different from the previous state."""
    previous_state = load_state(state_file_path)

    # Filter out previous selections
    available_sub_genres = [sg for sg in SUB_GENRES if sg != previous_state.get('sub_genre')]
    available_themes = [t for t in THEMES if t != previous_state.get('theme')]
    available_settings = [s for s in SETTINGS if s != previous_state.get('setting')]

    # Randomly select new ones
    new_sub_genre = random.choice(available_sub_genres)
    new_theme = random.choice(available_themes)
    new_setting = random.choice(available_settings)

    new_state = {
        'sub_genre': new_sub_genre,
        'theme': new_theme,
        'setting': new_setting
    }

    # Save the new state
    save_state(new_state, state_file_path)

    # Output as JSON to stdout
    print(json.dumps(new_state))
    return new_state

if __name__ == '__main__':
    generate_seed()
