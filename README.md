📊 Marketing Campaign Analysis

End-to-End Data Analytics Project (Python | SQL | Streamlit)

🚀 Project Overview

This project performs an end-to-end marketing campaign analysis to understand customer behavior, campaign effectiveness, and high-value customer segments.
The analysis helps businesses identify ideal target customers, optimize marketing strategies, and improve campaign ROI.

The project covers the complete analytics pipeline:
Data Cleaning → EDA → Segmentation → SQL Analysis → Interactive Dashboard

🎯 Business Problem

A retail company ran multiple marketing campaigns and collected customer data including:

Demographics

Spending across product categories

Purchase channels

Campaign responses

Objective:
Transform raw data into actionable insights for marketing decision-making.

🧠 Key Questions Answered

Which customer segments respond best to campaigns?

How does spending vary by age, income, and family status?

Which channels are most used by high-value customers?

Who are the ideal target customers for future campaigns?

Are there under-served but high-engagement customers?

🛠️ Tech Stack

Python: Pandas, NumPy

EDA & Visualization: Matplotlib, Seaborn

Database: SQLite

SQL Tool: DBeaver

Dashboard: Streamlit

IDE: VS Code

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
