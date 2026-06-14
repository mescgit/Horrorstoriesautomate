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
    "Occult Horror",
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
    "Arctic Research Base",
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
    previous_genre = state.get("genre")
    previous_setting = state.get("setting")

    available_genres = [g for g in SUB_GENRES if g != previous_genre]
    available_settings = [s for s in SETTINGS if s != previous_setting]

    new_genre = random.choice(available_genres)
    new_setting = random.choice(available_settings)

    new_state = {"genre": new_genre, "setting": new_setting}
    save_state(new_state, state_file_path)

    return f"Genre: {new_genre}, Setting: {new_setting}"

if __name__ == "__main__":
    seed = generate_seed()
    print(seed)
