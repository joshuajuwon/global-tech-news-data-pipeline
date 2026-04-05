import requests
import os
import pandas as pd


def extract_tech_news(**kwargs):
    # 1. Get top story IDs
    top_ids_url = "https://hacker-news.firebaseio.com/v0/topstories.json"
    top_ids = requests.get(top_ids_url).json()[:20]

    stories = []
    for s_id in top_ids:
        item_url = f"https://hacker-news.firebaseio.com/v0/item/{s_id}.json"
        story = requests.get(item_url).json()
        if story:
            stories.append(story)

    # 2. Save into include folder
    base_path = os.path.dirname(__file__)
    raw_path = os.path.join(base_path, "extracted_news.csv")

    df = pd.DataFrame(stories)
    df.to_csv(raw_path, index=False)

    return raw_path


if __name__ == "__main__":
    extract_tech_news()
    print("--- SUCCESS: Tech News Extracted to include/extracted_news.csv! ---")