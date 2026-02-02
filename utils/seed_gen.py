import random

SUB_GENRES = [
    "Cosmic Horror",
    "Slasher",
    "Psychological Horror",
    "Folk Horror",
    "Found Footage"
]

THEMES = [
    "Isolation",
    "The Unknowable",
    "Family Secrets",
    "Loss of Control",
    "Forbidden Knowledge",
    "Transformation",
    "The Past Haunting the Present",
    "Survival",
    "Cursed Object",
    "Doppelganger"
]

SETTINGS = [
    "Abandoned Asylum",
    "Deep Forest",
    "Isolated Lighthouse",
    "Decrepit Manor",
    "Small Town with a Secret",
    "Suburban House",
    "Research Station",
    "Old Carnival",
    "Remote Cabin",
    "Forgotten Cave System"
]

def generate_seed():
    """
    Generates a random seed for a horror story.
    Returns:
        dict: containing 'sub_genre', 'theme', and 'setting'.
    """
    seed = {
        "sub_genre": random.choice(SUB_GENRES),
        "theme": random.choice(THEMES),
        "setting": random.choice(SETTINGS)
    }
    return seed

if __name__ == "__main__":
    print(generate_seed())
