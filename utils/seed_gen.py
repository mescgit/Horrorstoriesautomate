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
    "Occult Horror"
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
    "Doppelganger"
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
    "Arctic Research Base"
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
    last_sub_genre = state.get('sub_genre')
    last_theme = state.get('theme')
    last_setting = state.get('setting')

    while True:
        sub_genre = random.choice(SUB_GENRES)
        theme = random.choice(THEMES)
        setting = random.choice(SETTINGS)

        # Ensure no immediate repetition for any component
        if (sub_genre != last_sub_genre and
            theme != last_theme and
            setting != last_setting):
            break

    new_state = {
        'sub_genre': sub_genre,
        'theme': theme,
        'setting': setting
    }

    save_state(new_state)
    return new_state

if __name__ == "__main__":
    seed = generate_seed()
    print(json.dumps(seed, indent=2))
