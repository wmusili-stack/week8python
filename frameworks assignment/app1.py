import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# Load dataset (sample for speed)
df = pd.read_csv(r"metadata.csv\metadata.csv", nrows=5000)
df['year'] = pd.to_datetime(df['publish_time'], errors='coerce').dt.year

st.title("CORD-19 Data Explorer")
st.write("An interactive app to explore COVID-19 research papers metadata.")

# Year range slider
min_year, max_year = int(df['year'].min()), int(df['year'].max())
year_range = st.slider("Select year range", min_year, max_year, (2020, 2021))

# Filter data
filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

st.subheader("Sample of Data")
st.write(filtered_df.head())
