import json
import random
import os
import sys

SUB_GENRES = [
    "Cosmic Horror", "Slasher", "Psychological Horror", "Folk Horror",
    "Found Footage", "Body Horror", "Gothic Horror", "Occult Horror"
]

THEMES = [
    "Isolation", "Curse", "Madness", "Transformation", "The Unknown",
    "Ritual", "Past Coming Back", "Technological Horror", "Nature's Revenge",
    "Doppelganger"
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

def save_state(seed):
    with open(STATE_FILE, 'w') as f:
        json.dump(seed, f)

def generate_seed():
    last_seed = load_state()

    # Try to find a valid seed combination.
    # To prevent infinite loops in theoretical edge cases (though unlikely here), we can limit attempts.
    for _ in range(1000):
        sub_genre = random.choice(SUB_GENRES)
        theme = random.choice(THEMES)
        setting = random.choice(SETTINGS)

        if last_seed:
            # Ensure no element is repeated from the immediate previous run
            if (sub_genre == last_seed.get("sub_genre") or
                theme == last_seed.get("theme") or
                setting == last_seed.get("setting")):
                continue

        seed = {
            "sub_genre": sub_genre,
            "theme": theme,
            "setting": setting
        }
        return seed

    # Fallback if we somehow can't find a unique one (should imply logic error or tiny lists)
    # Just return whatever was generated last attempt or a random one to avoid crash
    return {
        "sub_genre": sub_genre,
        "theme": theme,
        "setting": setting
    }

if __name__ == "__main__":
    seed = generate_seed()
    save_state(seed)
    print(json.dumps(seed))
