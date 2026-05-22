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
        with open(state_file_path, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def save_state(state, state_file_path="utils/state.txt"):
    with open(state_file_path, "w") as f:
        json.dump(state, f)

def generate_seed(state_file_path="utils/state.txt"):
    state = load_state(state_file_path)
    previous_subgenres = state.get("previous_subgenres", [])
    previous_settings = state.get("previous_settings", [])

    available_subgenres = [s for s in SUBGENRES if s not in previous_subgenres]
    if not available_subgenres:
        available_subgenres = SUBGENRES

    available_settings = [s for s in SETTINGS if s not in previous_settings]
    if not available_settings:
        available_settings = SETTINGS

    subgenre = random.choice(available_subgenres)
    setting = random.choice(available_settings)

    # Keep track of the last few to avoid repetition
    previous_subgenres.append(subgenre)
    previous_settings.append(setting)

    # We only care about avoiding the *immediate* previous ones per constraints,
    # but let's keep the last 3 for good variety.
    state["previous_subgenres"] = previous_subgenres[-3:]
    state["previous_settings"] = previous_settings[-3:]

    save_state(state, state_file_path)

    return {
        "subgenre": subgenre,
        "setting": setting
    }

if __name__ == "__main__":
    seed = generate_seed()
    print(f"Seed Generated: {seed}")
