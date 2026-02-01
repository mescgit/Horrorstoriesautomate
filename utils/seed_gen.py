import random
import json
import time

def generate_seed():
    sub_genres = ["Cosmic Horror", "Slasher", "Psychological", "Folk Horror", "Found Footage"]
    themes = ["Isolation", "Madness", "Transformation", "The Unknown", "Curse", "Revenge", "Survival", "Loss"]
    settings = ["Abandoned Hospital", "Deep Forest", "Remote Cabin", "Old Lighthouse", "Suburban House", "Subway Station", "Arctic Research Base", "Desert Highway"]

    seed_data = {
        "timestamp": int(time.time()),
        "sub_genre": random.choice(sub_genres),
        "theme": random.choice(themes),
        "setting": random.choice(settings)
    }

    return seed_data

if __name__ == "__main__":
    print(json.dumps(generate_seed(), indent=4))
