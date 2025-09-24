import pandas as pd

filepath = "metadata.csv/metadata.csv"

# Load only first 5 rows
df = pd.read_csv(filepath, nrows=5)
print(df.shape)

print(df.columns)
print(df.head(3))   # show first 3 rows

print(df[['title','abstract','publish_time','authors','journal']].isnull().sum())

# Convert publish_time to datetime
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

# Extract year
df['year'] = df['publish_time'].dt.year

# Abstract word count
df['abstract_word_count'] = df['abstract'].fillna("").apply(lambda x: len(x.split()))

print(df[['publish_time', 'year', 'abstract_word_count']].head())


year_counts = df['year'].value_counts().sort_index()
print(year_counts)

top_journals = df['journal'].value_counts().head(10)
print(top_journals)

from collections import Counter
import re

# Drop missing titles
titles = df['title'].dropna()

# Combine and clean words
all_words = " ".join(titles).lower()
words = re.findall(r'\b\w+\b', all_words)  # keep only words

# Count most common words
word_freq = Counter(words)
print(word_freq.most_common(20))  # top 20 words



import matplotlib.pyplot as plt

# Count publications per year
year_counts = df['year'].value_counts().sort_index()

# Bar plot
plt.figure(figsize=(8,5))
plt.bar(year_counts.index, year_counts.values, color='skyblue')
plt.title("Publications by Year")
plt.xlabel("Year")
plt.ylabel("Number of Papers")
plt.show()

# Count the top 10 journals
top_journals = df['journal'].value_counts().head(10)

# Bar plot
plt.figure(figsize=(10,6))
top_journals.plot(kind='bar', color='lightgreen')
plt.title("Top 10 Journals Publishing COVID-19 Research")
plt.xlabel("Journal")
plt.ylabel("Number of Papers")
plt.xticks(rotation=45, ha="right")
plt.show()


# Count the paper counts per source
paper_counts = df['source_x'].value_counts()

# Bar plot
plt.figure(figsize=(10,6))
paper_counts.plot(kind='bar', color='lightgreen')
plt.title("Paper Counts by Source")
plt.xlabel("Sources")
plt.ylabel("Number of Papers")
plt.xticks(rotation=45, ha="right")
plt.show()

from wordcloud import WordCloud
import matplotlib.pyplot as plt

# Combine all titles into one big string
all_titles = " ".join(str(title) for title in df['title'].dropna())

# Generate the word cloud
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(all_titles)

# Plot it
plt.figure(figsize=(10,6))
plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")  # Hide axis
plt.title("Word Cloud of Paper Titles", fontsize=16)
plt.show()
