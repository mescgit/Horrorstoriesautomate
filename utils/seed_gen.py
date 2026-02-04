import json
import random
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATE_FILE = os.path.join(BASE_DIR, 'state.txt')

SUB_GENRES = [
    "Cosmic Horror", "Slasher", "Psychological", "Folk Horror",
    "Found Footage", "Gothic", "Body Horror", "Paranormal"
]

THEMES = [
    "Isolation", "Madness", "The Unseen", "Revenge",
    "Cursed Objects", "Ancient Rituals", "Survival", "Doppelgangers"
]

SETTINGS = [
    "Abandoned Hospital", "Deep Woods", "Isolated Lighthouse",
    "Old Manor", "Suburban House", "Space Station",
    "Desert Town", "Snowbound Cabin"
]

def load_state():
    if not os.path.exists(STATE_FILE):
        return {}
    try:
        with open(STATE_FILE, 'r') as f:
            content = f.read().strip()
            if not content:
                return {}
            return json.loads(content)
    except json.JSONDecodeError:
        return {}

def save_state(state):
    with open(STATE_FILE, 'w') as f:
        json.dump(state, f, indent=2)

def get_next_subgenre(last_subgenre):
    if not last_subgenre or last_subgenre not in SUB_GENRES:
        return SUB_GENRES[0]

    idx = SUB_GENRES.index(last_subgenre)
    next_idx = (idx + 1) % len(SUB_GENRES)
    return SUB_GENRES[next_idx]

def get_random_item(items, recent_items):
    available = [i for i in items if i not in recent_items]
    if not available:
        # If all items were recently used (unlikely with short history), reset
        available = items
    return random.choice(available)

def main():
    state = load_state()

    last_subgenre = state.get('last_subgenre')
    recent_themes = state.get('recent_themes', [])
    recent_settings = state.get('recent_settings', [])

    # Select Sub-genre
    sub_genre = get_next_subgenre(last_subgenre)

    # Select Theme
    theme = get_random_item(THEMES, recent_themes)

    # Select Setting
    setting = get_random_item(SETTINGS, recent_settings)

    # Update State
    state['last_subgenre'] = sub_genre

    # Update recent lists (keep last 3)
    recent_themes.append(theme)
    if len(recent_themes) > 3:
        recent_themes.pop(0)
    state['recent_themes'] = recent_themes

    recent_settings.append(setting)
    if len(recent_settings) > 3:
        recent_settings.pop(0)
    state['recent_settings'] = recent_settings

    save_state(state)

    output = {
        "sub_genre": sub_genre,
        "theme": theme,
        "setting": setting
    }

    print(json.dumps(output))

if __name__ == "__main__":
    main()
