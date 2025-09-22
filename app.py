# Part 1: Data Loading and Exploration
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("metadata.csv")

print(df.shape)       # Rows, columns
print(df.info())      # Data types
print(df.head())      # First few rows
print(df.isnull().sum())  # Missing values
print(df.describe())  # Summary statistics

# Part 2: Data Cleaning & Preparation
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year
df['month'] = df['publish_time'].dt.month
df['day'] = df['publish_time'].dt.day

df['abstract_word_count'] = df['abstract'].astype(str).apply(lambda x: len(x.split()))

# Part 3: Analysis & Visualization
year_counts = df['year'].value_counts().sort_index() # Publications by year
year_counts.plot(kind='bar')

top_journals = df['journal'].value_counts().head(10) # Top journals
top_journals.plot(kind='bar')

# Word frequency analysis in titles
from collections import Counter
words = " ".join(df['title'].dropna()).split()
common_words = Counter(words).most_common(20)

# Part 4: Streamlit

st.title("CORD-19 Data Explorer")
st.write("Simple exploration of COVID-19 research papers")

# Slider for year range
year_range = st.slider("Select year range:", 2019, 2022, (2020, 2021))
filtered = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

# Publications over time
year_counts = filtered['year'].value_counts().sort_index()
st.bar_chart(year_counts)

# Show data sample
st.write(filtered[['title', 'journal', 'year']].head())