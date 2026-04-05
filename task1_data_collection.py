import requests
import time
import json
import os
from datetime import datetime

# Configuration and Constants
TOP_STORIES_URL = "https://hacker-news.firebaseio.com/v0/topstories.json"
ITEM_URL = "https://hacker-news.firebaseio.com/v0/item/{}.json"
HEADERS = {"User-Agent": "TrendPulse/1.0"}

CATEGORIES = {
    "technology": ["AI", "software", "tech", "code", "computer", "data", "cloud", "API", "GPU", "LLM"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["NFL", "NBA", "FIFA", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "NASA", "genome"],
    "entertainment": ["movie", "film", "music", "Netflix", "game", "book", "show", "award", "streaming"]
}

def get_category(title):
    """Assigns a category based on keywords found in the title."""
    if not title:
        return None
    title_lower = title.lower()
    for category, keywords in CATEGORIES.items():
        for word in keywords:
            if word.lower() in title_lower:
                return category
    return None

def fetch_trending_stories():
    all_extracted_data = []
    category_counts = {cat: 0 for cat in CATEGORIES}
    
    try:
        # Step 1: Fetch top story IDs
        response = requests.get(TOP_STORIES_URL, headers=HEADERS)
        response.raise_for_status()
        story_ids = response.json()[:500]  # Fetch first 500 as requested
        
        print("Starting data collection...")

        for story_id in story_ids:
            # Stop if we have 25 stories for every category (Total 125)
            if all(count >= 25 for count in category_counts.values()):
                break
                
            try:
                # Step 2: Fetch individual story details
                item_res = requests.get(ITEM_URL.format(story_id), headers=HEADERS)
                item_res.raise_for_status()
                story = item_res.json()
                
                if not story or story.get('type') != 'story':
                    continue
                
                title = story.get('title', '')
                category = get_category(title)
                
                # Check if story fits a category and we still need more for that category
                if category and category_counts[category] < 25:
                    # Extract specific fields required in Task 2
                    data_point = {
                        "post_id": story.get("id"),
                        "title": title,
                        "category": category,
                        "score": story.get("score", 0),
                        "num_comments": story.get("descendants", 0),
                        "author": story.get("by"),
                        "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    }
                    
                    all_extracted_data.append(data_point)
                    category_counts[category] += 1
                    
                    # Requirement: Wait 2 seconds between categories
                    # Note: The prompt asks for a sleep per category loop, 
                    # we implement a small logic check to trigger this.
                    if category_counts[category] == 25:
                        print(f"Reached 25 stories for {category}. Sleeping for 2 seconds...")
                        time.sleep(2)

            except Exception as e:
                print(f"Failed to fetch story {story_id}: {e}")
                continue

        # Step 3: Save to JSON
        save_data(all_extracted_data)

    except Exception as e:
        print(f"Critical error: {e}")

def save_data(data):
    """Creates directory and saves data to a timestamped JSON file."""
    if not os.path.exists('data'):
        os.makedirs('data')
        
    date_str = datetime.now().strftime("%Y%m%d")
    file_path = f"data/trends_{date_str}.json"
    
    with open(file_path, 'w') as f:
        json.dump(data, f, indent=4)
    
    print(f"Collected {len(data)} stories. Saved to {file_path}")

if __name__ == "__main__":
    fetch_trending_stories()