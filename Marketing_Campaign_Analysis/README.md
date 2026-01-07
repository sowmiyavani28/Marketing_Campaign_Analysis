📊 Marketing Campaign Analysis Project
📌 Project Overview

This project analyzes customer data from multiple marketing campaigns to understand customer behavior, campaign effectiveness, and high-value customer segments.
The goal is to help business stakeholders identify ideal target customers, optimize marketing strategies, and improve campaign response rates.

The project follows an end-to-end data analytics workflow using Python, SQL, and Streamlit.

🎯 Business Objectives

Identify customer segments with the highest campaign response

Analyze spending patterns across products and channels

Understand customer demographics (age, income, family status)

Identify high-value and ideal target customers

Provide actionable insights through an interactive dashboard

🛠️ Tech Stack Used

Python (Pandas, NumPy)

Data Visualization (Matplotlib, Seaborn)

SQL (SQLite)

Database Tool (DBeaver)

Dashboard (Streamlit)

IDE (VS Code)

MARKETING_CAMPAIGN_ANALYSIS
│
├── data
│   ├── marketing_campaign_data.csv
│   ├── marketing_data_dictionary.csv
│   ├── cleaned_marketing_data.csv
│   ├── eda_marketing_data.csv
│   └── final_marketing_data.csv
│
├── notes
│   ├── data_cleaning.ipynb
│   ├── eda.ipynb
│   └── segmentation.ipynb
│
├── load_to_sql.py
├── create_tables.sql
├── marketing.db
├── app.py
└── README.md
🔄 Project Workflow
1️⃣ Data Cleaning & Feature Engineering

Handled missing values

Converted date fields

Created new features:

Age

Customer tenure

Total spend

Total purchases

Children count

📄 Output: cleaned_marketing_data.csv

2️⃣ Exploratory Data Analysis (EDA)

Distribution analysis (Age, Income, Spend)

Campaign response analysis

Channel usage patterns

Relationship analysis (Income vs Response, Age vs Spend)

📊 Outputs:

Visualizations inside eda.ipynb

Business insights in markdown cells

📄 Output: eda_marketing_data.csv

3️⃣ Customer Segmentation

Rule-based segmentation using business logic:

High Income Customers

High Spenders (Top 10%)

Campaign Responders

Young Customers

Family Customers

High Web Engagement Customers

Ideal Target Customers

📄 Output: final_marketing_data.csv

4️⃣ SQL Analytics

Loaded data into SQLite

Created customers table

Ran analytical queries in DBeaver:

Campaign response rate

Segment-wise performance

Channel usage by high-value customers

Ideal target customer profiling

📄 Database: marketing.db

5️⃣ Streamlit Dashboard

An interactive dashboard built with Streamlit featuring:

KPI cards (Customers, Income, Spend, Response Rate)

Campaign response charts

Channel usage analysis

High-value customer view

Filters by Country and Campaign Response

▶ Run Dashboard

streamlit run app.py

📈 Key Insights

High-income and high-spending customers show significantly higher response rates

A small percentage of customers contribute disproportionately to revenue

Store purchases dominate across all segments

Certain customers show high engagement but low spending → retargeting opportunity

Ideal target customers are fewer but extremely valuable

📌 Business Recommendations

Focus campaigns on high-income & high-spender segments

Personalize offers for frequent web visitors

Strengthen store-based promotions

Retarget under-served high-engagement customers

Optimize campaigns based on country-wise performance