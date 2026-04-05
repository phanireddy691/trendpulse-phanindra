import pandas as pd
import numpy as np

def run_analysis():
    # 1. Load and Explore
    try:
        df = pd.read_csv('data/trends_clean.csv')
    except FileNotFoundError:
        print("Error: trends_clean.csv not found. Please run Task 2 first.")
        return

    print(f"Loaded data: {df.shape}")
    print("\nFirst 5 rows:")
    print(df.head())

    avg_score = df['score'].mean()
    avg_comments = df['num_comments'].mean()
    print(f"\nAverage score : {avg_score:,.0f}")
    print(f"Average comments: {avg_comments:,.0f}")

    # 2. Basic Analysis with NumPy
    # Converting columns to NumPy arrays for calculation
    scores_array = df['score'].values
    
    print("\n--- NumPy Stats ---")
    print(f"Mean score : {np.mean(scores_array):,.0f}")
    print(f"Median score : {np.median(scores_array):,.0f}")
    print(f"Std deviation: {np.std(scores_array):,.0f}")
    print(f"Max score : {np.max(scores_array)}")
    print(f"Min score : {np.min(scores_array)}")

    # Finding category with most stories
    top_category = df['category'].value_counts().idxmax()
    cat_count = df['category'].value_counts().max()
    print(f"\nMost stories in: {top_category} ({cat_count} stories)")

    # Finding the most commented story
    max_comments_idx = df['num_comments'].idxmax()
    most_commented_story = df.loc[max_comments_idx]
    print(f"Most commented story: \"{most_commented_story['title']}\" — {most_commented_story['num_comments']:,} comments")

    # 3. Add New Columns
    # Engagement formula: comments / (score + 1)
    df['engagement'] = df['num_comments'] / (df['score'] + 1)
    
    # Is Popular: True if score > average score
    df['is_popular'] = df['score'] > avg_score

    # 4. Save the Result
    output_file = 'data/trends_analysed.csv'
    df.to_csv(output_file, index=False)
    print(f"\nSaved to {output_file}")

if __name__ == "__main__":
    run_analysis()