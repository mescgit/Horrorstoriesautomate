import json
import random
import os

STATE_FILE = os.path.join(os.path.dirname(__file__), 'state.txt')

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

def get_random_choice(options, last_choice):
    if not last_choice:
        return random.choice(options)

    available_options = [opt for opt in options if opt != last_choice]
    # If for some reason only the last choice is available (e.g. list of 1), return it
    if not available_options:
        return last_choice

    return random.choice(available_options)

def main():
    state = load_state()

    last_sub_genre = state.get('sub_genre')
    last_theme = state.get('theme')
    last_setting = state.get('setting')

    new_sub_genre = get_random_choice(SUB_GENRES, last_sub_genre)
    new_theme = get_random_choice(THEMES, last_theme)
    new_setting = get_random_choice(SETTINGS, last_setting)

    new_state = {
        'sub_genre': new_sub_genre,
        'theme': new_theme,
        'setting': new_setting
    }

    save_state(new_state)
    print(json.dumps(new_state))

if __name__ == "__main__":
    main()
