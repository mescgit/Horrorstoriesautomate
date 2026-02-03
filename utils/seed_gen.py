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
    "Found Footage"
]

THEMES = [
    "Isolation",
    "Loss of Identity",
    "Forbidden Knowledge",
    "Ancestral Curse",
    "Technological Singularity gone wrong",
    "Nature's Revenge",
    "Paranoia",
    "Obsession"
]

SETTINGS = [
    "An abandoned lighthouse",
    "A remote cabin during a snowstorm",
    "A decrepit subway station",
    "A dense, fog-covered forest",
    "A dusty antique shop",
    "An isolated research station",
    "A forgotten amusement park",
    "A flooded basement"
]

def load_state():
    if os.path.exists(STATE_FILE):
        try:
            with open(STATE_FILE, 'r') as f:
                return json.load(f)
        except json.JSONDecodeError:
            pass
    return {}

def save_state(state):
    with open(STATE_FILE, 'w') as f:
        json.dump(state, f)

def get_next_sub_genre(last_sub_genre):
    try:
        index = SUB_GENRES.index(last_sub_genre)
        next_index = (index + 1) % len(SUB_GENRES)
        return SUB_GENRES[next_index]
    except ValueError:
        return random.choice(SUB_GENRES)

def get_random_non_repeating(options, last_value):
    """Selects a random option different from the last used value."""
    available = [opt for opt in options if opt != last_value]
    if not available:
        return random.choice(options)
    return random.choice(available)

def main():
    state = load_state()
    last_sub_genre = state.get('last_sub_genre')
    last_theme = state.get('last_theme')
    last_setting = state.get('last_setting')

    sub_genre = get_next_sub_genre(last_sub_genre)
    theme = get_random_non_repeating(THEMES, last_theme)
    setting = get_random_non_repeating(SETTINGS, last_setting)

    # Update state
    state['last_sub_genre'] = sub_genre
    state['last_theme'] = theme
    state['last_setting'] = setting
    save_state(state)

    seed = {
        "sub_genre": sub_genre,
        "theme": theme,
        "setting": setting
    }

    print(json.dumps(seed, indent=2))

if __name__ == "__main__":
    main()
