import json
import os
import random
from datetime import datetime

DEFAULT_STATE_FILE = "utils/state.txt"

SUB_GENRES = [
    "Cosmic Horror", "Slasher", "Psychological Horror", "Folk Horror",
    "Found Footage", "Body Horror", "Gothic Horror", "Occult Horror"
]

SETTINGS = [
    "Abandoned Asylum", "Remote Cabin", "Deep Forest", "Space Station",
    "Suburban House", "Old Lighthouse", "Underground Bunker", "High School",
    "Small Village", "Arctic Research Base"
]

def load_state(state_file_path=DEFAULT_STATE_FILE):
    if not os.path.exists(state_file_path):
        return {}
    try:
        with open(state_file_path, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def save_state(state, state_file_path=DEFAULT_STATE_FILE):
    os.makedirs(os.path.dirname(state_file_path) or '.', exist_ok=True)
    with open(state_file_path, 'w') as f:
        json.dump(state, f)

def generate_seed(state_file_path=DEFAULT_STATE_FILE):
    state = load_state(state_file_path)

    last_genre = state.get('last_genre', None)
    last_setting = state.get('last_setting', None)

    available_genres = [g for g in SUB_GENRES if g != last_genre]
    available_settings = [s for s in SETTINGS if s != last_setting]

    genre = random.choice(available_genres)
    setting = random.choice(available_settings)

    state['last_genre'] = genre
    state['last_setting'] = setting

    save_state(state, state_file_path)

    return {"genre": genre, "setting": setting}

if __name__ == "__main__":
    seed = generate_seed()
    print(f"Generated Seed - Genre: {seed['genre']}, Setting: {seed['setting']}")
