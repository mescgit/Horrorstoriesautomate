import random
import datetime

SUB_GENRES = [
    "Cosmic Horror",
    "Slasher",
    "Psychological Horror",
    "Folk Horror",
    "Found Footage"
]

THEMES = [
    "The fragility of the mind",
    "Ancestral curses",
    "Technological singularity gone wrong",
    "Isolation and paranoia",
    "The return of the repressed",
    "Nature fighting back",
    "Loss of identity"
]

SETTINGS = [
    "A lighthouse cut off by a storm",
    "An abandoned subway station",
    "A deep-sea research facility",
    "A quaint village with a dark secret",
    "A midnight convenience store",
    "A forgotten library",
    "A decrepit carnival"
]

def generate_seed():
    sub_genre = random.choice(SUB_GENRES)
    theme = random.choice(THEMES)
    setting = random.choice(SETTINGS)
    timestamp = datetime.datetime.now().isoformat()

    print(f"Timestamp: {timestamp}")
    print(f"Sub-genre: {sub_genre}")
    print(f"Theme: {theme}")
    print(f"Setting: {setting}")

if __name__ == "__main__":
    generate_seed()
