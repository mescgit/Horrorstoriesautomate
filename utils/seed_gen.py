import os
import json
import random

STATE_FILE = 'utils/state.txt'

SUB_GENRES = ["Cosmic Horror", "Slasher", "Psychological Horror", "Folk Horror", "Found Footage"]
THEMES = ["Isolation", "The Unknown", "Madness", "Revenge", "Cursed Object", "Doppelgänger", "Ancient Evil"]
SETTINGS = ["Abandoned Asylum", "Deep Forest", "Remote Cabin", "Old Lighthouse", "Suburban House", "Derelict Space Station", "Foggy Moor"]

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

def main():
    state = load_state()

    # Sub-genre rotation
    last_genre = state.get('last_genre')
    if last_genre in SUB_GENRES:
        last_index = SUB_GENRES.index(last_genre)
        next_index = (last_index + 1) % len(SUB_GENRES)
        current_genre = SUB_GENRES[next_index]
    else:
        current_genre = SUB_GENRES[0]

    # Theme and Setting Randomization
    # Avoid immediate repetition
    last_theme = state.get('last_theme')
    last_setting = state.get('last_setting')

    available_themes = [t for t in THEMES if t != last_theme]
    available_settings = [s for s in SETTINGS if s != last_setting]

    current_theme = random.choice(available_themes)
    current_setting = random.choice(available_settings)

    # Update state
    state['last_genre'] = current_genre
    state['last_theme'] = current_theme
    state['last_setting'] = current_setting

    save_state(state)

    # Output for the "Engine" (Me) to use
    print(json.dumps({
        "sub_genre": current_genre,
        "theme": current_theme,
        "setting": current_setting
    }))

if __name__ == "__main__":
    main()
