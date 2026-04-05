import pandas as pd
import os
import glob

def process_data():
    # 1. Load the JSON file (finding the most recent one in the data folder)
    data_folder = 'data'
    json_files = glob.glob(os.path.join(data_folder, 'trends_*.json'))
    
    if not json_files:
        print("No JSON files found in data/ folder.")
        return

    # Pick the most recent file
    latest_file = max(json_files, key=os.path.getctime)
    df = pd.read_json(latest_file)
    print(f"Loaded {len(df)} stories from {latest_file}")

    # 2. Clean the Data
    
    # Duplicates: remove rows with the same post_id
    df = df.drop_duplicates(subset=['post_id'])
    print(f"After removing duplicates: {len(df)}")

    # Missing values: drop rows where post_id, title, or score is missing
    df = df.dropna(subset=['post_id', 'title', 'score'])
    print(f"After removing nulls: {len(df)}")

    # Data types: ensure score and num_comments are integers
    df['score'] = df['score'].astype(int)
    df['num_comments'] = df['num_comments'].astype(int)

    # Low quality: remove stories where score is less than 5
    df = df[df['score'] >= 5]
    print(f"After removing low scores: {len(df)}")

    # Whitespace: strip extra spaces from the title column
    df['title'] = df['title'].str.strip()

    # 3. Save as CSV
    output_path = 'data/trends_clean.csv'
    df.to_csv(output_path, index=False)
    
    print(f"Saved {len(df)} rows to {output_path}")
    
    # Summary: how many stories per category
    print("\nStories per category:")
    print(df['category'].value_counts())

if __name__ == "__main__":
    process_data()