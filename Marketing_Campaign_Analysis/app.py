import streamlit as st
import pandas as pd
import sqlite3

# Page configuration
st.set_page_config(page_title="Marketing Campaign Dashboard", layout="wide")

st.title("📊 Marketing Campaign Analysis Dashboard")

# Load data from SQLite
@st.cache_data
def load_data():
    conn = sqlite3.connect("marketing.db")
    df = pd.read_sql("SELECT * FROM customers", conn)
    conn.close()
    return df

df = load_data()

# Sidebar filters
st.sidebar.header("🔎 Filter Options")

country = st.sidebar.multiselect(
    "Select Country",
    options=df["Country"].unique(),
    default=df["Country"].unique()
)

response = st.sidebar.selectbox(
    "Campaign Response",
    options=["All", 1, 0]
)

# Apply filters
filtered_df = df[df["Country"].isin(country)]

if response != "All":
    filtered_df = filtered_df[filtered_df["Response"] == response]

# KPI Section
st.subheader("📌 Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Customers", filtered_df.shape[0])
col2.metric("Avg Income", round(filtered_df["Income"].mean(), 0))
col3.metric("Avg Total Spend", round(filtered_df["Total_Spend"].mean(), 0))
col4.metric("Response Rate (%)", round(filtered_df["Response"].mean() * 100, 2))

# Charts
st.subheader("📈 Insights & Visualizations")

col5, col6 = st.columns(2)

with col5:
    st.write("### Campaign Response Count")
    st.bar_chart(filtered_df["Response"].value_counts())

with col6:
    st.write("### Average Spend by Channel")
    channel_avg = filtered_df[
        ["NumWebPurchases", "NumCatalogPurchases", "NumStorePurchases"]
    ].mean()
    st.bar_chart(channel_avg)

# High value customers
st.subheader("💎 High Value Customers")

high_value = filtered_df[filtered_df["High_Spender"] == 1]

st.write("Number of High Spenders:", high_value.shape[0])
st.write(high_value[["Age", "Income", "Total_Spend", "Country"]].head(10))
