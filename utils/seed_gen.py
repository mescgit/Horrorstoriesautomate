import json
import random
import os
import sys

STATE_FILE = os.path.join(os.path.dirname(__file__), 'state.txt')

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
    "Madness",
    "Revenge",
    "Survival",
    "The Unknown",
    "Transformation",
    "Loss",
    "Paranoia"
]

SETTINGS = [
    "Abandoned Asylum",
    "Deep Woods",
    "Isolated Cabin",
    "Old Mansion",
    "Suburban Neighborhood",
    "Space Station",
    "Arctic Research Base",
    "Deserted Island"
]

def load_state():
    if not os.path.exists(STATE_FILE):
        return {"last_sub_genre": None, "last_theme": None, "last_setting": None}
    try:
        with open(STATE_FILE, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {"last_sub_genre": None, "last_theme": None, "last_setting": None}

def save_state(state):
    with open(STATE_FILE, 'w') as f:
        json.dump(state, f, indent=4)

def get_random_choice(choices, last_choice):
    available = [c for c in choices if c != last_choice]
    if not available:
        available = choices
    return random.choice(available)

def main():
    state = load_state()

    sub_genre = get_random_choice(SUB_GENRES, state.get("last_sub_genre"))
    theme = get_random_choice(THEMES, state.get("last_theme"))
    setting = get_random_choice(SETTINGS, state.get("last_setting"))

    new_state = {
        "last_sub_genre": sub_genre,
        "last_theme": theme,
        "last_setting": setting
    }

    save_state(new_state)

    print(json.dumps(new_state))

if __name__ == "__main__":
    main()
