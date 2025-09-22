# movie_analysis.py

# 1. Import Libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 2. Load Dataset
# Replace 'movies.csv' with your dataset path
df = pd.read_csv('movies.csv')

# 3. Data Cleaning
df = df.dropna(subset=['Budget', 'BoxOffice', 'Rating', 'Genre'])
df['Budget'] = pd.to_numeric(df['Budget'], errors='coerce')
df['BoxOffice'] = pd.to_numeric(df['BoxOffice'], errors='coerce')
df['Rating'] = pd.to_numeric(df['Rating'], errors='coerce')
df.dropna(inplace=True)

# 4. ROI Calculation
df['ROI'] = (df['BoxOffice'] - df['Budget']) / df['Budget']

# 5. Exploratory Data Analysis (EDA)

# 5.1 Genre Distribution
plt.figure(figsize=(10,6))
sns.countplot(data=df, x='Genre', order=df['Genre'].value_counts().index)
plt.title('Distribution of Movies by Genre')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('genre_distribution.png')
plt.show()

# 5.2 Ratings vs ROI
plt.figure(figsize=(10,6))
sns.scatterplot(data=df, x='ROI', y='Rating', hue='Genre', alpha=0.7)
plt.title('Ratings vs ROI by Genre')
plt.xlabel('Return on Investment (ROI)')
plt.ylabel('IMDb Rating')
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.savefig('ratings_vs_roi.png')
plt.show()

# 5.3 Top 10 Movies by ROI
top10_roi = df.sort_values(by='ROI', ascending=False).head(10)
plt.figure(figsize=(10,6))
sns.barplot(data=top10_roi, x='ROI', y='Title', palette='viridis')
plt.title('Top 10 Movies by ROI')
plt.xlabel('ROI')
plt.ylabel('Movie Title')
plt.tight_layout()
plt.savefig('top10_roi.png')
plt.show()

# 6. Save Cleaned Dataset
df.to_csv('movies_cleaned.csv', index=False)

print("Movie Data Analysis Completed. Charts saved and cleaned dataset exported as movies_cleaned.csv")