import json
import random
import os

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

def load_state(state_file_path="utils/state.txt"):
    if not os.path.exists(state_file_path):
        return {}
    try:
        with open(state_file_path, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def save_state(state, state_file_path="utils/state.txt"):
    os.makedirs(os.path.dirname(state_file_path), exist_ok=True)
    with open(state_file_path, 'w') as f:
        json.dump(state, f, indent=4)

def generate_seed(state_file_path="utils/state.txt"):
    state = load_state(state_file_path)

    recent_genres = state.get('recent_genres', [])
    recent_settings = state.get('recent_settings', [])

    available_genres = [g for g in SUB_GENRES if g not in recent_genres[-2:]]
    available_settings = [s for s in SETTINGS if s not in recent_settings[-2:]]

    if not available_genres:
        available_genres = SUB_GENRES
    if not available_settings:
        available_settings = SETTINGS

    chosen_genre = random.choice(available_genres)
    chosen_setting = random.choice(available_settings)

    recent_genres.append(chosen_genre)
    recent_settings.append(chosen_setting)

    state['recent_genres'] = recent_genres[-5:]
    state['recent_settings'] = recent_settings[-5:]

    save_state(state, state_file_path)

    return {
        "sub_genre": chosen_genre,
        "setting": chosen_setting
    }

if __name__ == "__main__":
    seed = generate_seed()
    print(f"Generated Seed:")
    print(f"Sub-genre: {seed['sub_genre']}")
    print(f"Setting: {seed['setting']}")
