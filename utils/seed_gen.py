import json
import random
import os

DEFAULT_STATE_FILE = "utils/state.txt"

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

def load_state(state_file_path=DEFAULT_STATE_FILE):
    if not os.path.exists(state_file_path):
        return {}
    try:
        with open(state_file_path, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def save_state(state, state_file_path=DEFAULT_STATE_FILE):
    with open(state_file_path, "w") as f:
        json.dump(state, f)

def generate_seed(state_file_path=DEFAULT_STATE_FILE):
    state = load_state(state_file_path)

    last_genre = state.get("last_genre")
    last_setting = state.get("last_setting")

    available_genres = [g for g in SUB_GENRES if g != last_genre]
    available_settings = [s for s in SETTINGS if s != last_setting]

    if not available_genres:
        available_genres = SUB_GENRES
    if not available_settings:
        available_settings = SETTINGS

    new_genre = random.choice(available_genres)
    new_setting = random.choice(available_settings)

    state["last_genre"] = new_genre
    state["last_setting"] = new_setting

    save_state(state, state_file_path)

    print(f"Sub-genre: {new_genre}")
    print(f"Setting: {new_setting}")

    return {"sub_genre": new_genre, "setting": new_setting}

if __name__ == "__main__":
    generate_seed()
