Perfect 👌 Here’s a clean draft you can hand in (you can copy this into Word, Google Docs, or even attach as a PDF).

CORD-19 Dataset Assignment Report
Part 1: Data Loading and Exploration

I began by loading the metadata.csv file into a pandas DataFrame. Since the full dataset was very large (over 1GB), I worked with a smaller sample (about 5,000 rows) to allow smoother analysis.

Basic exploration included:

Checking dimensions of the dataset.

Inspecting column data types.

Verifying missing values (important columns had no critical nulls).

Generating simple statistics for numerical columns.

Part 2: Data Cleaning and Preparation

I prepared the dataset for analysis by:

Converting the publish_time column into datetime format.

Extracting publication year into a new year column.

Creating new derived features (e.g., abstract word count).

Ensuring missing values were handled appropriately.

Part 3: Data Analysis and Visualization

I performed several analyses:

Publications by Year: Counted how many papers were published each year.

Top Journals and Sources: Identified journals and sources with the most COVID-19 papers.

Word Frequency in Titles: Analyzed most common words in paper titles.

Visualizations included:

Bar charts showing publications per year and per source.

A word cloud of paper titles to highlight most frequent keywords.

Part 4: Streamlit Application

I built a simple Streamlit app (app1.py) that:

Displays dataset samples.

Allows basic interactive exploration (e.g., year range selection).

Shows visualizations (publications over time, top sources, word cloud).

Part 5: Reflection

This project gave me hands-on experience with the data science workflow: data loading, cleaning, analysis, visualization, and application building.

Challenges:

The dataset was too large to open directly, so I learned to work with subsets.

Installing and running Streamlit required extra setup.

Key Learnings:

How to handle large datasets efficiently.

Practical use of pandas and matplotlib for exploration.

Building a simple interactive app with Streamlit.

Overall, this assignment strengthened my confidence in Python for data science and helped me practice real-world skills in data analysis and visualization.