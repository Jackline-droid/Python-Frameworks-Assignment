import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# -------------------------------
# Setup
# -------------------------------
st.title("CORD-19 Research Papers Analysis")
st.write("This app shows a basic analysis of COVID-19 research papers using a sample of the CORD-19 dataset.")

# Create folder to save charts
if not os.path.exists("charts"):
    os.makedirs("charts")

# -------------------------------
# Load Dataset
# -------------------------------
df = pd.read_csv("metadata_sample.csv")
df = df.dropna(subset=['title', 'abstract'])
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

# -------------------------------
# Papers per Year
# -------------------------------
papers_per_year = df['publish_time'].dt.year.value_counts().sort_index()
st.subheader("Number of Papers Published per Year")
st.bar_chart(papers_per_year)

# Save chart as PNG
fig1, ax1 = plt.subplots(figsize=(10,5))
papers_per_year.plot(kind='bar', ax=ax1, color='skyblue')
ax1.set_title("Papers Published Per Year")
ax1.set_xlabel("Year")
ax1.set_ylabel("Number of Papers")
plt.tight_layout()
fig1.savefig("charts/papers_per_year.png", dpi=300)
plt.close(fig1)

# -------------------------------
# Top 10 Journals
# -------------------------------
top_journals = df['journal'].value_counts().head(10)
st.subheader("Top 10 Journals by Paper Count")
fig2, ax2 = plt.subplots(figsize=(10,5))
sns.barplot(x=top_journals.values, y=top_journals.index, palette='viridis', ax=ax2)
st.pyplot(fig2)
fig2.savefig("charts/top_journals.png", dpi=300)
plt.close(fig2)

# -------------------------------
# Year slider for filtering
# -------------------------------
years = df['publish_time'].dt.year.dropna().unique()
years = sorted(years)
year_range = st.slider("Select Year Range", min_value=int(min(years)), max_value=int(max(years)),
                       value=(int(min(years)), int(max(years))))
df_filtered = df[df['publish_time'].dt.year.between(year_range[0], year_range[1])]
st.write(f"Showing papers published between {year_range[0]} and {year_range[1]}")

# Filtered papers per year chart
papers_per_year_filtered = df_filtered['publish_time'].dt.year.value_counts().sort_index()
st.subheader("Number of Papers Published per Year (Filtered)")
st.bar_chart(papers_per_year_filtered)

# Save filtered chart
fig3, ax3 = plt.subplots(figsize=(10,5))
papers_per_year_filtered.plot(kind='bar', ax=ax3, color='lightgreen')
ax3.set_title("Filtered Papers per Year")
ax3.set_xlabel("Year")
ax3.set_ylabel("Number of Papers")
plt.tight_layout()
fig3.savefig("charts/papers_per_year_filtered.png", dpi=300)
plt.close(fig3)

# Filtered Top Journals chart
top_journals_filtered = df_filtered['journal'].value_counts().head(10)
st.subheader("Top 10 Journals by Paper Count (Filtered)")
fig4, ax4 = plt.subplots(figsize=(10,5))
sns.barplot(x=top_journals_filtered.values, y=top_journals_filtered.index, palette='viridis', ax=ax4)
st.pyplot(fig4)
fig4.savefig("charts/top_journals_filtered.png", dpi=300)
plt.close(fig4)

# -------------------------------
# Journal search
# -------------------------------
journal_search = st.text_input("Filter by Journal Name (leave empty for all journals)")
if journal_search:
    df_filtered = df_filtered[df_filtered['journal'].str.contains(journal_search, case=False, na=False)]
    st.write(f"Showing papers from journals containing: '{journal_search}'")

# -------------------------------
# Keyword search
# -------------------------------
keyword_search = st.text_input("Search by Keyword in Title or Abstract (leave empty for all)")
if keyword_search:
    df_filtered = df_filtered[df_filtered['title'].str.contains(keyword_search, case=False, na=False) |
                              df_filtered['abstract'].str.contains(keyword_search, case=False, na=False)]
    st.write(f"Showing papers containing keyword: '{keyword_search}'")

# -------------------------------
# Filtered charts after search
# -------------------------------
papers_per_year_filtered2 = df_filtered['publish_time'].dt.year.value_counts().sort_index()
st.bar_chart(papers_per_year_filtered2)
fig5, ax5 = plt.subplots(figsize=(10,5))
papers_per_year_filtered2.plot(kind='bar', ax=ax5, color='orange')
plt.tight_layout()
fig5.savefig("charts/papers_per_year_search.png", dpi=300)
plt.close(fig5)

top_journals_filtered2 = df_filtered['journal'].value_counts().head(10)
fig6, ax6 = plt.subplots(figsize=(10,5))
sns.barplot(x=top_journals_filtered2.values, y=top_journals_filtered2.index, palette='viridis', ax=ax6)
st.pyplot(fig6)
fig6.savefig("charts/top_journals_search.png", dpi=300)
plt.close(fig6)

# -------------------------------
# Display filtered papers
# -------------------------------
st.subheader("Filtered Papers")
st.write(f"Total papers found: {len(df_filtered)}")
columns_to_show = ['publish_time', 'journal', 'title', 'abstract']
st.dataframe(df_filtered[columns_to_show], height=400)

st.success("✅ All charts displayed and saved in the 'charts/' folder.")
