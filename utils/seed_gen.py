import json
import random
import os

SUB_GENRES = [
    "Cosmic Horror", "Slasher", "Psychological Horror", "Folk Horror",
    "Found Footage", "Body Horror", "Gothic Horror", "Occult Horror"
]

THEMES = [
    "Isolation", "Curse", "Madness", "Transformation", "The Unknown",
    "Ritual", "Past Coming Back", "Technological Horror", "Nature's Revenge",
    "Doppelganger"
]

SETTINGS = [
    "Abandoned Asylum", "Remote Cabin", "Deep Forest", "Space Station",
    "Suburban House", "Old Lighthouse", "Underground Bunker", "High School",
    "Small Village", "Arctic Research Base"
]

def load_state(state_file_path=None):
    if state_file_path is None:
        state_file_path = os.path.join(os.path.dirname(__file__), 'state.txt')
    try:
        with open(state_file_path, 'r') as f:
            content = f.read().strip()
            if not content:
                return {}
            return json.loads(content)
    except FileNotFoundError:
        return {}

def save_state(state, state_file_path=None):
    if state_file_path is None:
        state_file_path = os.path.join(os.path.dirname(__file__), 'state.txt')
    with open(state_file_path, 'w') as f:
        json.dump(state, f, indent=4)

def generate_seed(state_file_path=None):
    prev_state = load_state(state_file_path)
    prev_theme = prev_state.get('theme')
    prev_setting = prev_state.get('setting')
    prev_sub_genre = prev_state.get('sub_genre')

    available_themes = [t for t in THEMES if t != prev_theme]
    available_settings = [s for s in SETTINGS if s != prev_setting]
    available_sub_genres = [sg for sg in SUB_GENRES if sg != prev_sub_genre]

    new_theme = random.choice(available_themes)
    new_setting = random.choice(available_settings)
    new_sub_genre = random.choice(available_sub_genres)

    new_state = {
        'theme': new_theme,
        'setting': new_setting,
        'sub_genre': new_sub_genre
    }

    save_state(new_state, state_file_path)
    return new_state

if __name__ == '__main__':
    seed = generate_seed()
    print(json.dumps(seed, indent=4))
