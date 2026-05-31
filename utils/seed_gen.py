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

DEFAULT_STATE_FILE = "utils/state.txt"

def load_state(state_file_path=DEFAULT_STATE_FILE):
    if not os.path.exists(state_file_path):
        return {}
    try:
        with open(state_file_path, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def save_state(state, state_file_path=DEFAULT_STATE_FILE):
    with open(state_file_path, 'w') as f:
        json.dump(state, f)

def generate_seed(state_file_path=DEFAULT_STATE_FILE):
    state = load_state(state_file_path)

    recent_subgenres = state.get('recent_subgenres', [])
    recent_settings = state.get('recent_settings', [])

    available_subgenres = [s for s in SUBGENRES if s not in recent_subgenres]
    if not available_subgenres:
        available_subgenres = SUBGENRES
        recent_subgenres = []

    available_settings = [s for s in SETTINGS if s not in recent_settings]
    if not available_settings:
        available_settings = SETTINGS
        recent_settings = []

    selected_subgenre = random.choice(available_subgenres)
    selected_setting = random.choice(available_settings)

    recent_subgenres.append(selected_subgenre)
    recent_settings.append(selected_setting)

    # Keep only the last 3 to avoid long-term depletion of options
    state['recent_subgenres'] = recent_subgenres[-3:]
    state['recent_settings'] = recent_settings[-3:]

    save_state(state, state_file_path)

    return {
        "subgenre": selected_subgenre,
        "setting": selected_setting
    }

if __name__ == "__main__":
    seed = generate_seed()
    print(f"Generated Seed: {seed}")
