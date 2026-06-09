import json
import os
import datetime

SUB_GENRES = [
    "Cosmic Horror", "Slasher", "Psychological Horror", "Folk Horror",
    "Found Footage", "Body Horror", "Gothic Horror", "Occult Horror"
]

SETTINGS = [
    "Abandoned Asylum", "Remote Cabin", "Deep Forest", "Space Station",
    "Suburban House", "Old Lighthouse", "Underground Bunker", "High School",
    "Small Village", "Arctic Research Base"
]

DEFAULT_STATE_FILE = "utils/state.txt"

def load_state(state_file_path=DEFAULT_STATE_FILE):
    if not os.path.exists(state_file_path):
        return {}
    try:
        with open(state_file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def save_state(state, state_file_path=DEFAULT_STATE_FILE):
    with open(state_file_path, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)

def generate_seed(state_file_path=DEFAULT_STATE_FILE):
    state = load_state(state_file_path)

    # Rotate through sub-genres and settings.
    sub_genre_idx = state.get("sub_genre_idx", -1)
    setting_idx = state.get("setting_idx", -1)

    # Increment indices
    sub_genre_idx = (sub_genre_idx + 1) % len(SUB_GENRES)
    setting_idx = (setting_idx + 1) % len(SETTINGS)

    sub_genre = SUB_GENRES[sub_genre_idx]
    setting = SETTINGS[setting_idx]

    # Save the new state
    state["sub_genre_idx"] = sub_genre_idx
    state["setting_idx"] = setting_idx
    state["last_run"] = datetime.datetime.now().isoformat()
    state["last_sub_genre"] = sub_genre
    state["last_setting"] = setting

    save_state(state, state_file_path)

    print(f"Seed Generated:")
    print(f"Sub-genre: {sub_genre}")
    print(f"Setting: {setting}")
    return sub_genre, setting

if __name__ == "__main__":
    generate_seed()
