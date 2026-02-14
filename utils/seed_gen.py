import json
import random
import os

# Constants
THEMES = [
    "Isolation", "Curse", "Madness", "Transformation", "The Unknown",
    "Ritual", "Past Coming Back", "Technological Horror", "Nature's Revenge", "Doppelganger"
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

STATE_FILE = os.path.join(os.path.dirname(__file__), 'state.txt')

def load_state():
    if os.path.exists(STATE_FILE):
        try:
            with open(STATE_FILE, 'r') as f:
                return json.load(f)
        except json.JSONDecodeError:
            return {}
    return {}

def save_state(state):
    with open(STATE_FILE, 'w') as f:
        json.dump(state, f)

def generate_seed():
    state = load_state()
    last_theme = state.get('theme')
    last_sub_genre = state.get('sub_genre')
    last_setting = state.get('setting')

    # Select new theme
    theme = random.choice(THEMES)
    while theme == last_theme and len(THEMES) > 1:
        theme = random.choice(THEMES)

    # Select new sub-genre
    sub_genre = random.choice(SUB_GENRES)
    while sub_genre == last_sub_genre and len(SUB_GENRES) > 1:
        sub_genre = random.choice(SUB_GENRES)

    # Select new setting
    setting = random.choice(SETTINGS)
    while setting == last_setting and len(SETTINGS) > 1:
        setting = random.choice(SETTINGS)

    new_state = {
        'theme': theme,
        'sub_genre': sub_genre,
        'setting': setting
    }

    save_state(new_state)
    print(json.dumps(new_state))

if __name__ == "__main__":
    generate_seed()
