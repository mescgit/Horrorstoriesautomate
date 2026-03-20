import json
import os
import random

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

THEMES = [
    "Isolation",
    "Curse",
    "Madness",
    "Transformation",
    "The Unknown",
    "Ritual",
    "Past Coming Back",
    "Technological Horror",
    "Nature's Revenge",
    "Doppelganger",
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


def load_state(state_file_path: str = None) -> dict:
    if state_file_path is None:
        state_file_path = os.path.join(os.path.dirname(__file__), "state.txt")
    if not os.path.exists(state_file_path):
        return {}
    try:
        with open(state_file_path, "r") as f:
            return json.load(f)
    except Exception:
        return {}


def save_state(state: dict, state_file_path: str = None) -> None:
    if state_file_path is None:
        state_file_path = os.path.join(os.path.dirname(__file__), "state.txt")
    with open(state_file_path, "w") as f:
        json.dump(state, f, indent=4)


def generate_seed(state_file_path: str = None) -> dict:
    previous_state = load_state(state_file_path)

    # Filter out previous choices
    available_sub_genres = [g for g in SUB_GENRES if g != previous_state.get("sub_genre")]
    if not available_sub_genres:
        available_sub_genres = SUB_GENRES

    available_themes = [t for t in THEMES if t != previous_state.get("theme")]
    if not available_themes:
        available_themes = THEMES

    available_settings = [s for s in SETTINGS if s != previous_state.get("setting")]
    if not available_settings:
        available_settings = SETTINGS

    # Select new choices
    new_sub_genre = random.choice(available_sub_genres)
    new_theme = random.choice(available_themes)
    new_setting = random.choice(available_settings)

    new_state = {
        "sub_genre": new_sub_genre,
        "theme": new_theme,
        "setting": new_setting,
    }

    save_state(new_state, state_file_path)
    return new_state


if __name__ == "__main__":
    seed = generate_seed()
    print(json.dumps(seed, indent=4))
