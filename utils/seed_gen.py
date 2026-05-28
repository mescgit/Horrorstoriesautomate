import json
import random
import os

SUBGENRES = [
    "Cosmic Horror", "Slasher", "Psychological Horror", "Folk Horror",
    "Found Footage", "Body Horror", "Gothic Horror", "Occult Horror"
]

SETTINGS = [
    "Abandoned Asylum", "Remote Cabin", "Deep Forest", "Space Station",
    "Suburban House", "Old Lighthouse", "Underground Bunker", "High School",
    "Small Village", "Arctic Research Base"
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

    recent_subgenres = state.get("recent_subgenres", [])
    recent_settings = state.get("recent_settings", [])

    available_subgenres = [sg for sg in SUBGENRES if sg not in recent_subgenres]
    if not available_subgenres:
        available_subgenres = SUBGENRES
        recent_subgenres = []

    available_settings = [st for st in SETTINGS if st not in recent_settings]
    if not available_settings:
        available_settings = SETTINGS
        recent_settings = []

    chosen_subgenre = random.choice(available_subgenres)
    chosen_setting = random.choice(available_settings)

    recent_subgenres.append(chosen_subgenre)
    recent_settings.append(chosen_setting)

    # Keep only the last few to allow rotation but prevent immediate repetition
    if len(recent_subgenres) > len(SUBGENRES) // 2:
        recent_subgenres.pop(0)
    if len(recent_settings) > len(SETTINGS) // 2:
        recent_settings.pop(0)

    state["recent_subgenres"] = recent_subgenres
    state["recent_settings"] = recent_settings

    save_state(state, state_file_path)

    return {
        "subgenre": chosen_subgenre,
        "setting": chosen_setting
    }

if __name__ == "__main__":
    seed = generate_seed()
    print(f"Generated Seed - Subgenre: {seed['subgenre']}, Setting: {seed['setting']}")
