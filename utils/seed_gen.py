import json
import random
import time

def load_state(state_file_path='utils/state.txt'):
    try:
        with open(state_file_path, 'r') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_state(state, state_file_path='utils/state.txt'):
    with open(state_file_path, 'w') as f:
        json.dump(state, f)

def generate_seed(state_file_path='utils/state.txt'):
    sub_genres = [
        "Cosmic Horror", "Slasher", "Psychological Horror",
        "Folk Horror", "Found Footage", "Body Horror",
        "Gothic Horror", "Occult Horror"
    ]
    settings = [
        "Abandoned Asylum", "Remote Cabin", "Deep Forest",
        "Space Station", "Suburban House", "Old Lighthouse",
        "Underground Bunker", "High School", "Small Village",
        "Arctic Research Base"
    ]

    state = load_state(state_file_path)
    last_genre = state.get("last_genre")
    last_setting = state.get("last_setting")

    # Filter out the last used to avoid consecutive repetition
    available_genres = [g for g in sub_genres if g != last_genre]
    available_settings = [s for s in settings if s != last_setting]

    # Use current time as random seed
    random.seed(time.time())

    genre = random.choice(available_genres)
    setting = random.choice(available_settings)

    new_state = {
        "last_genre": genre,
        "last_setting": setting
    }

    save_state(new_state, state_file_path)

    return genre, setting

if __name__ == "__main__":
    genre, setting = generate_seed()
    print(f"Seed generated - Genre: {genre}, Setting: {setting}")
