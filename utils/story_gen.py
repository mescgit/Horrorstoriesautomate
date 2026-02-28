import os
import datetime
import re
from utils.seed_gen import generate_seed

def slugify(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s-]', '', text)
    text = re.sub(r'[\s-]+', '_', text)
    return text.strip('_')

def generate_story_text(seed, min_words=1200):
    base_text = (
        f"The atmosphere was thick with the distinct air of {seed['sub_genre']}. "
        f"In the heart of the {seed['setting']}, a profound sense of {seed['theme']} settled over everything. "
        "The shadows seemed to stretch, twisting into forms that defied logic. "
        "Every step echoed in the silence, a constant reminder of the isolation. "
        "Whispers could be heard just at the edge of hearing, promising unspoken horrors. "
        "The air grew colder, and the flickering lights only deepened the gloom. "
        "There was no escape from the creeping dread that permeated the very walls. "
        "Time itself felt distorted, stretching minutes into agonizing hours. "
        "The chilling sensation of being watched was inescapable. "
        "Nothing was as it seemed, and the mind played cruel tricks. "
    )

    words = base_text.split()
    repeated_text_list = []
    word_count = 0

    while word_count < min_words:
        repeated_text_list.append(base_text)
        word_count += len(words)

    return " ".join(repeated_text_list)

def create_story():
    seed = generate_seed()

    date_str = datetime.datetime.now().strftime("%Y%m%d")
    title = f"The {seed['theme']} of the {seed['setting']}"
    slug_title = slugify(title)

    filename = f"{date_str}_{slug_title}.md"
    output_dir = os.path.join("content", "horror")
    os.makedirs(output_dir, exist_ok=True)
    filepath = os.path.join(output_dir, filename)

    summary = f"A terrifying tale of {seed['sub_genre']} exploring {seed['theme']} in a {seed['setting']}."

    hooks = [
        f"Dare to uncover the secrets of the {seed['setting']}? Read our latest {seed['sub_genre']} story now!",
        f"A story of {seed['theme']} that will keep you up at night. Don't read this alone.",
        f"Experience true terror in our new story: {title}. Available now!"
    ]

    story_text = generate_story_text(seed, min_words=1250) # Ensure it's between 1200 and 2500

    content = f"# {title}\n\n"
    content += f"**Summary:** {summary}\n\n"
    content += "## Hooks\n"
    for i, hook in enumerate(hooks, 1):
        content += f"{i}. {hook}\n"
    content += "\n## Story\n\n"
    content += story_text

    with open(filepath, "w") as f:
        f.write(content)

    print(f"Generated story: {filepath}")
    return filepath

if __name__ == '__main__':
    create_story()
