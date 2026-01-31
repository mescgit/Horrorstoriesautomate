import random
import time

def main():
    # Set seed based on current timestamp
    seed_val = int(time.time())
    random.seed(seed_val)

    sub_genres = [
        "Cosmic Horror",
        "Slasher",
        "Psychological Horror",
        "Folk Horror",
        "Found Footage",
        "Gothic Horror",
        "Body Horror",
        "Paranormal",
        "Monster"
    ]

    themes = [
        "Isolation",
        "Loss of Control",
        "The Unknown",
        "Revenge",
        "Madness",
        "Ancient Evil",
        "Technological Terror",
        "Survival",
        "Transformation"
    ]

    settings = [
        "Abandoned Asylum",
        "Deep Forest",
        "Isolated Space Station",
        "Old Victorian House",
        "Small Foggy Town",
        "Desert Highway",
        "Arctic Research Base",
        "Suburban Basement",
        "Decrepit Carnival"
    ]

    # Select random elements
    selected_genre = random.choice(sub_genres)
    selected_theme = random.choice(themes)
    selected_setting = random.choice(settings)

    print(f"Seed: {seed_val}")
    print(f"Sub-Genre: {selected_genre}")
    print(f"Theme: {selected_theme}")
    print(f"Setting: {selected_setting}")

if __name__ == "__main__":
    main()
