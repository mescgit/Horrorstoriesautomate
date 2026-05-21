import json
import random
import os

SUB_GENRES = [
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

    recent_sub_genres = state.get("recent_sub_genres", [])
    recent_settings = state.get("recent_settings", [])

    available_sub_genres = [sg for sg in SUB_GENRES if sg not in recent_sub_genres]
    if not available_sub_genres:
        available_sub_genres = SUB_GENRES

    available_settings = [s for s in SETTINGS if s not in recent_settings]
    if not available_settings:
        available_settings = SETTINGS

    chosen_sub_genre = random.choice(available_sub_genres)
    chosen_setting = random.choice(available_settings)

    recent_sub_genres.append(chosen_sub_genre)
    if len(recent_sub_genres) > 3: # Keep last few
        recent_sub_genres.pop(0)

    recent_settings.append(chosen_setting)
    if len(recent_settings) > 3:
        recent_settings.pop(0)

    state["recent_sub_genres"] = recent_sub_genres
    state["recent_settings"] = recent_settings

    save_state(state, state_file_path)

    print(f"Chosen Sub-Genre: {chosen_sub_genre}")
    print(f"Chosen Setting: {chosen_setting}")
    return chosen_sub_genre, chosen_setting

if __name__ == "__main__":
    generate_seed()
