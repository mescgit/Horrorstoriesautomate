import json
import os
import random
import re

THEMES = [
    "Isolation", "Curse", "Madness", "Transformation", "The Unknown",
    "Ritual", "Past Coming Back", "Technological Horror", "Nature's Revenge",
    "Doppelganger"
]

SUB_GENRES = [
    "Cosmic Horror", "Slasher", "Psychological Horror", "Folk Horror",
    "Found Footage", "Body Horror", "Gothic Horror", "Occult Horror"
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
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_state(state, state_file_path=None):
    if state_file_path is None:
        state_file_path = os.path.join(os.path.dirname(__file__), 'state.txt')
    with open(state_file_path, 'w') as f:
        json.dump(state, f, indent=4)

def generate_seed(state_file_path=None):
    state = load_state(state_file_path)

    available_themes = [t for t in THEMES if t != state.get('theme')]
    available_sub_genres = [sg for sg in SUB_GENRES if sg != state.get('sub_genre')]
    available_settings = [s for s in SETTINGS if s != state.get('setting')]

    new_theme = random.choice(available_themes)
    new_sub_genre = random.choice(available_sub_genres)
    new_setting = random.choice(available_settings)

    new_state = {
        'theme': new_theme,
        'sub_genre': new_sub_genre,
        'setting': new_setting
    }

    save_state(new_state, state_file_path)
    return new_state

def parse_markdown_sections(markdown_text, section_name):
    """
    Parses a Markdown text to extract a section by its name.
    Uses regex to delimit the end of the section by either end-of-string or another H2 (#) header.
    """
    pattern = r'## ' + re.escape(section_name) + r'\s*(.*?)(?:$|\n#)'
    match = re.search(pattern, markdown_text, re.DOTALL)
    if match:
        return match.group(1).strip()
    return None

if __name__ == '__main__':
    seed = generate_seed()
    print(json.dumps(seed, indent=4))
