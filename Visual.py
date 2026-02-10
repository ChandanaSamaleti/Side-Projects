import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

# Page configuration
st.set_page_config(page_title="History of Nobel Prize Winners", layout="wide")

# MAIN HEADING (TOP)
st.markdown(
    "<h1 style='text-align: center;'>History of Nobel Prize Winners</h1>",
    unsafe_allow_html=True
)
st.markdown(
    "<p style='text-align: center;'>A Data Visualization Dashboard</p>",
    unsafe_allow_html=True
)

# Load data
df = pd.read_csv("nobel.csv")
sns.set(style="whitegrid")

# ---------------- ROW 1 ----------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("Nobel Prizes Awarded Over Time")
    fig1, ax1 = plt.subplots()
    df['year'].value_counts().sort_index().plot(ax=ax1)
    ax1.set_xlabel("Year")
    ax1.set_ylabel("Number of Prizes")
    st.pyplot(fig1)

with col2:
    st.subheader("Distribution of Nobel Prize Categories")
    fig2, ax2 = plt.subplots()
    sns.countplot(y="category", data=df, ax=ax2)
    ax2.set_xlabel("Number of Prizes")
    ax2.set_ylabel("Category")
    st.pyplot(fig2)

# ---------------- ROW 2 ----------------
col3, col4 = st.columns(2)

with col3:
    st.subheader("Gender Distribution of Nobel Laureates")
    fig3, ax3 = plt.subplots()
    df['sex'].value_counts().plot(kind="pie", autopct='%1.1f%%', ax=ax3)
    ax3.set_ylabel("")
    st.pyplot(fig3)

with col4:
    st.subheader("Top 10 Countries by Number of Nobel Laureates")
    top_countries = df['birth_country'].value_counts().head(10)
    fig4, ax4 = plt.subplots()
    top_countries.plot(kind="bar", ax=ax4)
    ax4.set_xlabel("Country")
    ax4.set_ylabel("Number of Laureates")
    st.pyplot(fig4)

# ---------------- FULL WIDTH ----------------
st.subheader("Heatmap Showing Nobel Prizes by Category and Year")
pivot = df.pivot_table(index='category', columns='year', values='prize', aggfunc='count')

fig5, ax5 = plt.subplots(figsize=(12,5))
sns.heatmap(pivot, cmap="YlGnBu", ax=ax5)
ax5.set_xlabel("Year")
ax5.set_ylabel("Category")
st.pyplot(fig5)

