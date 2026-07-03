import json
import os
import random

SUB_GENRES = [
    "Cosmic Horror",
    "Slasher",
    "Psychological Horror",
    "Folk Horror",
    "Found Footage",
    "Body Horror",
    "Gothic Horror",
    "Occult Horror",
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
    "Arctic Research Base",
]

def load_state(state_file_path="utils/state.txt"):
    if not os.path.exists(state_file_path):
        return {}
    try:
        with open(state_file_path, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def save_state(state, state_file_path="utils/state.txt"):
    with open(state_file_path, 'w') as f:
        json.dump(state, f)

def generate_seed(state_file_path="utils/state.txt"):
    state = load_state(state_file_path)
    last_genre = state.get("last_genre")
    last_setting = state.get("last_setting")

    available_genres = [g for g in SUB_GENRES if g != last_genre]
    available_settings = [s for s in SETTINGS if s != last_setting]

    if not available_genres:
        available_genres = SUB_GENRES
    if not available_settings:
        available_settings = SETTINGS

    selected_genre = random.choice(available_genres)
    selected_setting = random.choice(available_settings)

    state["last_genre"] = selected_genre
    state["last_setting"] = selected_setting
    save_state(state, state_file_path)

    print(f"Genre: {selected_genre}")
    print(f"Setting: {selected_setting}")
    return selected_genre, selected_setting

if __name__ == "__main__":
    generate_seed()
