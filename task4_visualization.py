import pandas as pd
import matplotlib.pyplot as plt
import os

def create_visualizations():
    # 1. Setup
    try:
        df = pd.read_csv('data/trends_analysed.csv')
    except FileNotFoundError:
        print("Error: trends_analysed.csv not found. Please run Task 3 first.")
        return

    # Create outputs folder if it doesn't exist
    if not os.path.exists('outputs'):
        os.makedirs('outputs')
    
    # Set a clean style for charts
    plt.style.use('ggplot')

    # 2. Chart 1: Top 10 Stories by Score
    plt.figure(figsize=(10, 6))
    top_10 = df.nlargest(10, 'score').sort_values('score', ascending=True)
    
    # Shorten titles longer than 50 characters for readability
    titles = [t[:50] + "..." if len(t) > 50 else t for t in top_10['title']]
    
    plt.barh(titles, top_10['score'], color='skyblue')
    plt.xlabel('Score')
    plt.title('Top 10 Trending Stories by Score')
    plt.tight_layout()
    plt.savefig('outputs/chart1_top_stories.png')
    print("Saved: chart1_top_stories.png")

    # 3. Chart 2: Stories per Category
    plt.figure(figsize=(8, 6))
    cat_counts = df['category'].value_counts()
    cat_counts.plot(kind='bar', color=['salmon', 'lightgreen', 'gold', 'orchid', 'cornflowerblue'])
    plt.xlabel('Category')
    plt.ylabel('Number of Stories')
    plt.title('Distribution of Stories per Category')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('outputs/chart2_categories.png')
    print("Saved: chart2_categories.png")

    # 4. Chart 3: Score vs Comments
    plt.figure(figsize=(8, 6))
    # Using 'is_popular' column to color the dots (Popular = Gold, Others = Blue)
    colors = df['is_popular'].map({True: 'gold', False: 'steelblue'})
    
    plt.scatter(df['score'], df['num_comments'], c=colors, alpha=0.6, edgecolors='w')
    plt.xlabel('Score')
    plt.ylabel('Number of Comments')
    plt.title('Score vs Number of Comments')
    
    # Add a simple legend manually
    from matplotlib.lines import Line2D
    legend_elements = [Line2D([0], [0], marker='o', color='w', label='Popular', markerfacecolor='gold', markersize=10),
                       Line2D([0], [0], marker='o', color='w', label='Regular', markerfacecolor='steelblue', markersize=10)]
    plt.legend(handles=legend_elements)
    
    plt.tight_layout()
    plt.savefig('outputs/chart3_scatter.png')
    print("Saved: chart3_scatter.png")

    # 5. Bonus: Dashboard (Combined Figure)
    fig, axs = plt.subplots(2, 2, figsize=(15, 12))
    fig.suptitle('TrendPulse Dashboard', fontsize=20)

    # Re-plot Top 10 on Dashboard
    axs[0, 0].barh(titles, top_10['score'], color='skyblue')
    axs[0, 0].set_title('Top 10 Stories')

    # Re-plot Categories on Dashboard
    cat_counts.plot(kind='bar', color='salmon', ax=axs[0, 1])
    axs[0, 1].set_title('Stories per Category')

    # Re-plot Scatter on Dashboard
    axs[1, 0].scatter(df['score'], df['num_comments'], c=colors, alpha=0.5)
    axs[1, 0].set_title('Score vs Comments')

    # Leave the 4th subplot empty or add a summary text
    axs[1, 1].axis('off')
    axs[1, 1].text(0.1, 0.5, f"Total Stories: {len(df)}\nAvg Score: {df['score'].mean():.1f}", fontsize=15)

    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    plt.savefig('outputs/dashboard.png')
    print("Saved: dashboard.png")

if __name__ == "__main__":
    create_visualizations()