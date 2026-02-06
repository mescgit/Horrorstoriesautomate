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
    "Forbidden Knowledge",
    "Unreliable Narrator",
    "Loss of Control",
    "Supernatural Entity",
    "Survival",
    "Corruption",
    "Family Curse"
]

SETTINGS = [
    "Abandoned Cabin",
    "Deep Forest",
    "Old Lighthouse",
    "Derelict Space Station",
    "Isolated Island",
    "Suburban House",
    "Hospital",
    "Antique Shop"
]

def load_state():
    if os.path.exists(STATE_FILE):
        try:
            with open(STATE_FILE, 'r') as f:
                return json.load(f)
        except json.JSONDecodeError:
            pass
    return None

def save_state(state):
    with open(STATE_FILE, 'w') as f:
        json.dump(state, f, indent=4)

def get_random_choice(options, last_choice):
    choice = random.choice(options)
    while choice == last_choice and len(options) > 1:
        choice = random.choice(options)
    return choice

def main():
    last_state = load_state()

    last_sub_genre = last_state.get('sub_genre') if last_state else None
    last_theme = last_state.get('theme') if last_state else None
    last_setting = last_state.get('setting') if last_state else None

    sub_genre = get_random_choice(SUB_GENRES, last_sub_genre)
    theme = get_random_choice(THEMES, last_theme)
    setting = get_random_choice(SETTINGS, last_setting)

    new_state = {
        'sub_genre': sub_genre,
        'theme': theme,
        'setting': setting
    }

    save_state(new_state)
    print(json.dumps(new_state))

if __name__ == "__main__":
    main()
