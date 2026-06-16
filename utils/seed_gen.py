import json
import random
import time
import os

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
        with open(state_file_path, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def save_state(state, state_file_path=DEFAULT_STATE_FILE):
    with open(state_file_path, "w") as f:
        json.dump(state, f)

def generate_seed(state_file_path=DEFAULT_STATE_FILE):
    state = load_state(state_file_path)

    last_sub_genre = state.get("last_sub_genre")
    last_setting = state.get("last_setting")

    available_sub_genres = [sg for sg in SUB_GENRES if sg != last_sub_genre]
    available_settings = [s for s in SETTINGS if s != last_setting]

    # Simple randomization using random + time
    random.seed(time.time())

    new_sub_genre = random.choice(available_sub_genres)
    new_setting = random.choice(available_settings)

    state["last_sub_genre"] = new_sub_genre
    state["last_setting"] = new_setting

    save_state(state, state_file_path)

    return {"sub_genre": new_sub_genre, "setting": new_setting}

if __name__ == "__main__":
    seed = generate_seed()
    print(f"Generated Seed - Sub-genre: {seed['sub_genre']}, Setting: {seed['setting']}")
