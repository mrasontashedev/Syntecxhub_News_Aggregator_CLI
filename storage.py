import json
import os

FILE_NAME = "headlines.json"


def load_data():

    if not os.path.exists(FILE_NAME):
        return []

    with open(FILE_NAME, "r") as f:
        return json.load(f)


def save_data(new_articles):

    existing = load_data()

    existing_titles = {article["headline"] for article in existing}

    for article in new_articles:

        if article["headline"] not in existing_titles:
            existing.append(article)

    with open(FILE_NAME, "w") as f:
        json.dump(existing, f, indent=4)