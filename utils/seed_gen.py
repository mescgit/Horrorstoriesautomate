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

def load_state(state_file_path='utils/state.txt'):
    try:
        if os.path.exists(state_file_path):
            with open(state_file_path, 'r') as f:
                return json.load(f)
    except json.JSONDecodeError:
        pass
    return {}

def save_state(state, state_file_path='utils/state.txt'):
    with open(state_file_path, 'w') as f:
        json.dump(state, f, indent=4)

def generate_seed(state_file_path='utils/state.txt'):
    state = load_state(state_file_path)

    last_subgenre = state.get('last_subgenre')
    last_setting = state.get('last_setting')

    available_subgenres = [s for s in SUBGENRES if s != last_subgenre]
    available_settings = [s for s in SETTINGS if s != last_setting]

    selected_subgenre = random.choice(available_subgenres)
    selected_setting = random.choice(available_settings)

    new_state = {
        'last_subgenre': selected_subgenre,
        'last_setting': selected_setting
    }

    save_state(new_state, state_file_path)

    return selected_subgenre, selected_setting

if __name__ == "__main__":
    subgenre, setting = generate_seed()
    print(f"Seed generated: Subgenre - {subgenre}, Setting - {setting}")
