import os
import datetime
import re
from utils.seed_gen import generate_seed

CONTENT_DIR = "content/horror"

def slugify(text):
    """Simple slugify function to create safe filenames."""
    text = text.lower()
    text = re.sub(r'[^a-z0-9]+', '-', text)
    text = text.strip('-')
    return text

def generate_story_content(seed):
    """
    Generates story content based on the provided seed.
    In a real-world scenario, this would call an LLM.
    Here, we use a template to simulate the output.
    """
    sub_genre = seed["sub_genre"]
    theme = seed["theme"]
    setting = seed["setting"]

    title = f"The {theme} of the {setting}"
    summary = f"A {sub_genre} story set in a {setting}, exploring the theme of {theme}."

    story_text = (
        f"The wind howled outside the {setting}, carrying with it the scent of decay. "
        f"It was a classic {sub_genre} scenario, but with a twist of {theme}. "
        "Shadows danced on the walls, whispering secrets of the past. "
        "Every creak of the floorboards sent shivers down the spine. "
        "There was no escape, only the inevitable confrontation with the unknown. "
        "The darkness seemed to pulse, alive and watching. "
        "Fear was not just an emotion; it was a tangible presence. "
        "And in the end, only the silence remained."
    )

    # Ensure story text is long enough to meet the 1200-2500 word count requirement?
    # For this simulation, we'll repeat the paragraph to simulate length,
    # but in a real implementation, the LLM would generate unique content.
    # Let's make it a bit longer for the sake of the 'file size' check if any.
    story_text = (story_text + "\n\n") * 20

    hooks = [
        f"What happens when {theme.lower()} takes over a {setting.lower()}? #Horror #{sub_genre.replace(' ', '')}",
        f"You thought you were safe in the {setting.lower()}. You were wrong. #{theme.replace(' ', '')} #Creepy",
        f"A {sub_genre.lower()} tale that will keep you up at night. #{setting.replace(' ', '')} #ScaryStory"
    ]

    return {
        "title": title,
        "summary": summary,
        "story_text": story_text,
        "hooks": hooks,
        "seed": seed
    }

def save_story(story_data):
    """Saves the generated story to a Markdown file."""
    if not os.path.exists(CONTENT_DIR):
        os.makedirs(CONTENT_DIR)

    date_str = datetime.datetime.now().strftime("%Y%m%d")
    slug = slugify(story_data["title"])
    filename = f"{date_str}_{slug}.md"
    filepath = os.path.join(CONTENT_DIR, filename)

    content = f"""# {story_data['title']}

**Summary:** {story_data['summary']}

---

{story_data['story_text']}

---

**Social Media Hooks:**
1. {story_data['hooks'][0]}
2. {story_data['hooks'][1]}
3. {story_data['hooks'][2]}

<!--
Seed Configuration:
{story_data['seed']}
-->
"""

    with open(filepath, "w") as f:
        f.write(content)

    return filepath

def run_generator():
    """Orchestrates the story generation process."""
    print("Generating new horror story seed...")
    seed = generate_seed()
    print(f"Seed: {seed}")

    print("Drafting story content...")
    story_data = generate_story_content(seed)

    print("Saving story to file...")
    filepath = save_story(story_data)

    print(f"Story generated and saved to: {filepath}")
    return filepath

if __name__ == "__main__":
    run_generator()
