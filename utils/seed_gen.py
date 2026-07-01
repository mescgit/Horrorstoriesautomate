import json
import random
import time
import os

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
        with open(state_file_path, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}
    except Exception:
        return {}

def save_state(state, state_file_path="utils/state.txt"):
    with open(state_file_path, "w") as f:
        json.dump(state, f)

def generate_seed(state_file_path="utils/state.txt"):
    state = load_state(state_file_path)

    last_subgenre = state.get("last_subgenre")
    last_setting = state.get("last_setting")

    available_subgenres = [sg for sg in SUBGENRES if sg != last_subgenre]
    available_settings = [st for st in SETTINGS if st != last_setting]

    random.seed(time.time())

    chosen_subgenre = random.choice(available_subgenres)
    chosen_setting = random.choice(available_settings)

    new_state = {
        "last_subgenre": chosen_subgenre,
        "last_setting": chosen_setting
    }

    save_state(new_state, state_file_path)

    return chosen_subgenre, chosen_setting

if __name__ == "__main__":
    subgenre, setting = generate_seed()
    print(f"Generated Subgenre: {subgenre}")
    print(f"Generated Setting: {setting}")
