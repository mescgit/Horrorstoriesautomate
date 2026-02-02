import random
import time
import os

SUB_GENRES = [
    "Cosmic Horror",
    "Slasher",
    "Psychological",
    "Folk Horror",
    "Found Footage"
]

THEMES = [
    "The fragility of the mind",
    "Isolation and paranoia",
    "The unknown lurking in familiar places",
    "Sins of the past returning",
    "Technology gone wrong",
    "Nature fighting back",
    "Loss of identity",
    "Unstoppable curse"
]

SETTINGS = [
    "An abandoned asylum",
    "A remote cabin in the woods",
    "A derelict space station",
    "A foggy seaside town",
    "A subway station at midnight",
    "An old library with forbidden books",
    "A suburban house with a dark secret",
    "A forgotten carnival"
]

STATE_FILE = os.path.join(os.path.dirname(__file__), "state.txt")

def generate_seed():
    """
    Generates a seed dictionary containing sub-genre, theme, and setting.
    Ensures rotation of sub-genres and avoids repetition of themes and settings.
    """
    seed_val = int(time.time())
    random.seed(seed_val)

    last_sub_genre = None
    last_theme = None
    last_setting = None

    if os.path.exists(STATE_FILE):
        try:
            with open(STATE_FILE, 'r') as f:
                lines = f.readlines()
                for line in lines:
                    parts = line.strip().split(':')
                    if len(parts) >= 2:
                        key = parts[0]
                        value = ":".join(parts[1:]) # Rejoin just in case value has colons
                        if key == "sub_genre": last_sub_genre = value
                        if key == "theme": last_theme = value
                        if key == "setting": last_setting = value
        except Exception as e:
            print(f"Warning: Could not read state file: {e}")

    # Select Sub-genre (Rotate)
    if last_sub_genre in SUB_GENRES:
        idx = SUB_GENRES.index(last_sub_genre)
        sub_genre = SUB_GENRES[(idx + 1) % len(SUB_GENRES)]
    else:
        sub_genre = random.choice(SUB_GENRES)

    # Select Theme (Avoid repetition)
    available_themes = [t for t in THEMES if t != last_theme]
    if not available_themes: # Should not happen unless list is 1 item
        available_themes = THEMES
    theme = random.choice(available_themes)

    # Select Setting (Avoid repetition)
    available_settings = [s for s in SETTINGS if s != last_setting]
    if not available_settings:
        available_settings = SETTINGS
    setting = random.choice(available_settings)

    # Save state
    try:
        with open(STATE_FILE, 'w') as f:
            f.write(f"sub_genre:{sub_genre}\n")
            f.write(f"theme:{theme}\n")
            f.write(f"setting:{setting}\n")
    except Exception as e:
        print(f"Warning: Could not write state file: {e}")

    return {
        "sub_genre": sub_genre,
        "theme": theme,
        "setting": setting,
        "seed": seed_val
    }

if __name__ == "__main__":
    import json
    print(json.dumps(generate_seed(), indent=2))
