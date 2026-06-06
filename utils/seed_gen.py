import json
import random
import os
import time

SUBGENRES = [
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

def load_state(state_file_path="utils/state.txt"):
    if not os.path.exists(state_file_path):
        return {}
    try:
        with open(state_file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def save_state(state, state_file_path="utils/state.txt"):
    with open(state_file_path, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=4)

def generate_seed(state_file_path="utils/state.txt"):
    state = load_state(state_file_path)

    last_subgenre = state.get("last_subgenre")
    last_setting = state.get("last_setting")

    available_subgenres = [sg for sg in SUBGENRES if sg != last_subgenre]
    if not available_subgenres:
        available_subgenres = SUBGENRES

    available_settings = [st for st in SETTINGS if st != last_setting]
    if not available_settings:
        available_settings = SETTINGS

    random.seed(time.time())

    new_subgenre = random.choice(available_subgenres)
    new_setting = random.choice(available_settings)

    new_state = {
        "last_subgenre": new_subgenre,
        "last_setting": new_setting
    }

    save_state(new_state, state_file_path)

    return new_subgenre, new_setting

if __name__ == "__main__":
    subgenre, setting = generate_seed()
    print(f"Generated Seed - Subgenre: {subgenre}, Setting: {setting}")
