import json
import os
import sys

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
    # Ensure directory exists
    os.makedirs(os.path.dirname(os.path.abspath(state_file_path)), exist_ok=True)
    with open(state_file_path, "w") as f:
        json.dump(state, f)

def generate_seed(state_file_path=DEFAULT_STATE_FILE):
    state = load_state(state_file_path)

    sub_genre_idx = state.get("sub_genre_idx", 0)
    setting_idx = state.get("setting_idx", 0)

    sub_genre = SUB_GENRES[sub_genre_idx]
    setting = SETTINGS[setting_idx]

    # Update state for next rotation
    new_sub_genre_idx = (sub_genre_idx + 1) % len(SUB_GENRES)
    new_setting_idx = (setting_idx + 1) % len(SETTINGS)

    state["sub_genre_idx"] = new_sub_genre_idx
    state["setting_idx"] = new_setting_idx

    save_state(state, state_file_path)

    return sub_genre, setting

if __name__ == "__main__":
    sub_genre, setting = generate_seed()
    print(f"Sub-genre: {sub_genre}")
    print(f"Setting: {setting}")
