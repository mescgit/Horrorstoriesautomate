import json
import random
import os
from datetime import datetime

STATE_FILE = os.path.join(os.path.dirname(__file__), 'state.txt')

SUB_GENRES = [
    "Cosmic Horror", "Slasher", "Psychological", "Folk Horror",
    "Found Footage", "Gothic", "Body Horror", "Paranormal"
]

THEMES = [
    "Isolation", "Revenge", "Madness", "Cursed Object",
    "Ancient Evil", "Survival", "Transformation", "Forbidden Knowledge",
    "Unreliable Narrator", "Technological Horror"
]

SETTINGS = [
    "Abandoned Cabin", "Deep Forest", "Old Asylum", "Remote Island",
    "Victorian Mansion", "Space Station", "Decrepit Carnival",
    "Suburban House", "Lighthouse", "Underground Bunker"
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
        json.dump(state, f, indent=4)

def get_random_choice(choices, last_choice):
    available = [c for c in choices if c != last_choice]
    return random.choice(available)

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
        'setting': new_setting,
        'timestamp': datetime.now().isoformat()
    }

    save_state(new_state)

    print(json.dumps(new_state))

if __name__ == "__main__":
    main()
