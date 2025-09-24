import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load your sample dataset
df = pd.read_csv("metadata_sample.csv")

# Ensure publish_time is datetime
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df = df.dropna(subset=['publish_time'])

# Create a folder to save charts
import os
if not os.path.exists("charts"):
    os.makedirs("charts")

# -------------------------------
# Chart 1: Papers per Year
# -------------------------------
papers_per_year = df['publish_time'].dt.year.value_counts().sort_index()
fig, ax = plt.subplots(figsize=(10,5))
papers_per_year.plot(kind='bar', ax=ax, color='skyblue')
ax.set_title("Papers Published Per Year")
ax.set_xlabel("Year")
ax.set_ylabel("Number of Papers")
plt.tight_layout()
plt.savefig("charts/papers_per_year.png", dpi=300)
plt.close(fig)  # Close to free memory

# -------------------------------
# Chart 2: Top 10 Journals
# -------------------------------
top_journals = df['journal'].value_counts().head(10)
fig, ax = plt.subplots(figsize=(10,5))
sns.barplot(x=top_journals.values, y=top_journals.index, palette='viridis', ax=ax)
ax.set_title("Top 10 Journals")
ax.set_xlabel("Number of Papers")
ax.set_ylabel("Journal")
plt.tight_layout()
plt.savefig("charts/top_journals.png", dpi=300)
plt.close(fig)

# -------------------------------
# Chart 3: Sources Count
# -------------------------------
top_sources = df['source_x'].value_counts().head(10)
fig, ax = plt.subplots(figsize=(10,5))
sns.barplot(x=top_sources.values, y=top_sources.index, palette='magma', ax=ax)
ax.set_title("Top 10 Sources")
ax.set_xlabel("Number of Papers")
ax.set_ylabel("Source")
plt.tight_layout()
plt.savefig("charts/top_sources.png", dpi=300)
plt.close(fig)

# -------------------------------
# Optional: Scatter Plot Example
# -------------------------------
# Example: length of title vs abstract (number of characters)
df['title_len'] = df['title'].astype(str).apply(len)
df['abstract_len'] = df['abstract'].astype(str).apply(len)

fig, ax = plt.subplots(figsize=(10,5))
sns.scatterplot(x='title_len', y='abstract_len', data=df, alpha=0.5)
ax.set_title("Title Length vs Abstract Length")
ax.set_xlabel("Title Length (chars)")
ax.set_ylabel("Abstract Length (chars)")
plt.tight_layout()
plt.savefig("charts/title_vs_abstract.png", dpi=300)
plt.close(fig)

print("✅ All charts saved in the 'charts' folder.")
