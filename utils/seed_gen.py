import json
import random
import os

# Define constants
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

STATE_FILE = os.path.join(os.path.dirname(__file__), "state.txt")

def load_state():
    if os.path.exists(STATE_FILE):
        try:
            with open(STATE_FILE, "r") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return None
    return None

def save_state(state):
    with open(STATE_FILE, "w") as f:
        json.dump(state, f)

def generate_seed():
    last_state = load_state()

    while True:
        theme = random.choice(THEMES)
        sub_genre = random.choice(SUB_GENRES)
        setting = random.choice(SETTINGS)

        new_state = {
            "theme": theme,
            "sub_genre": sub_genre,
            "setting": setting
        }

        if last_state is None:
             break

        # Ensure no overlap with previous state
        if (theme != last_state.get("theme") and
            sub_genre != last_state.get("sub_genre") and
            setting != last_state.get("setting")):
            break

    save_state(new_state)
    return new_state

if __name__ == "__main__":
    seed = generate_seed()
    print(json.dumps(seed))
