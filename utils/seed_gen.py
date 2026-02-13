import json
import random
import os
import sys

STATE_FILE = os.path.join(os.path.dirname(__file__), "state.txt")

SUB_GENRES = ["Cosmic Horror", "Slasher", "Psychological Horror", "Folk Horror", "Found Footage", "Body Horror", "Gothic Horror", "Occult Horror"]
THEMES = ["Isolation", "Madness", "The Unknown", "Ritual", "Transformation", "Curse", "Past Coming Back", "Technological Horror", "Nature's Revenge", "Doppelganger"]
SETTINGS = ["Abandoned Asylum", "Remote Cabin", "Deep Forest", "Space Station", "Suburban House", "Old Lighthouse", "Underground Bunker", "High School", "Small Village", "Arctic Research Base"]

def load_state():
    if os.path.exists(STATE_FILE):
        try:
            with open(STATE_FILE, "r") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return {}
    return {}

def save_state(state):
    with open(STATE_FILE, "w") as f:
        json.dump(state, f)

def get_new_seed(last_state):
    attempts = 0
    while attempts < 100: # Safety break
        sub_genre = random.choice(SUB_GENRES)
        theme = random.choice(THEMES)
        setting = random.choice(SETTINGS)

        if sub_genre != last_state.get("last_sub_genre") and \
           theme != last_state.get("last_theme") and \
           setting != last_state.get("last_setting"):
            return sub_genre, theme, setting
        attempts += 1

    # Fallback if unlucky or forced (e.g., small pool)
    return sub_genre, theme, setting

def main():
    last_state = load_state()
    sub_genre, theme, setting = get_new_seed(last_state)

    output = {
        "sub_genre": sub_genre,
        "theme": theme,
        "setting": setting
    }
    print(json.dumps(output))

    new_state = {
        "last_sub_genre": sub_genre,
        "last_theme": theme,
        "last_setting": setting
    }
    save_state(new_state)

if __name__ == "__main__":
    main()
