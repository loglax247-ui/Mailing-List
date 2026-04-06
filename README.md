SUMMARY:

RFM‑style segmentation using total net dollars + visualizations

This project analyzes customer spending behavior using a cleaned mailing‑list dataset. It applies tier segmentation logic, calculates distribution percentages, and generates visualizations to help understand customer value over time. The workflow is designed to be transparent, reproducible, and portfolio‑ready.

-----------------------------------------------------------------------------------------------------------------------------------------------
PROJECT GOALS:

Segment customers into spending tiers based on total net dollars.

Calculate the number of customers in each tier and their percentage of the total population.

Visualize spending behavior using:

Top 40 customers bar chart

Spending tier distribution pie chart

Spending tier vs. recency scatterplot

Compare long‑term spending behavior to 12‑month spending behavior.

-----------------------------------------------------------------------------------------------------------------------------------------------
DATA CLEANING SUMMARY:

The dataset includes several fields that required cleaning before analysis. Key transformations include:

total_net_dollars_clean

Converted to numeric

Removed currency symbols, commas, and invalid characters

Handled nulls and outliers

months_since_last_purchase_clean

Converted to integer

Replaced invalid values with NaN

Ensured consistency for recency analysis

Customer ID fields

Standardized formatting

Removed whitespace and non‑numeric noise

All cleaning steps are documented directly in Data Cleaning and SQL Workflow Documentation.txt with right‑aligned comments for clarity.

-----------------------------------------------------------------------------------------------------------------------------------------------
SPENDING TIER LOGIC:

Customers are grouped into tiers using pandas.cut():

python
bins = [0, 50, 100, 500, 3000]
labels = ['Low', 'Medium', 'High', 'VIP']
This creates four value‑based segments:

Tier	Range (USD)
Low	$0–$49
Medium	$50–$99
High	$100–$499
VIP	$500–$2999


Tier counts are sorted by category order (not frequency) to ensure accurate labeling in visualizations.

-----------------------------------------------------------------------------------------------------------------------------------------------
VISUALIZATIONS:

1. Top 40 Customers (Bar Chart)
Shows the highest‑value customers based on 12‑month spending.

2. Spending Tier Distribution (Pie Chart)
Displays the percentage of customers in each tier based on total net dollars spent.

3. Spending Tier Distribution [12 Months] (Pie Chart)
Displays the percentage of customers in each tier based on total net dollars spent in the past 12 months.

5. Spending Tier vs. Recency (Scatterplot)
Explores the relationship between customer value and time since last purchase.

All figures are saved automatically to the /images folder.

-----------------------------------------------------------------------------------------------------------------------------------------------
INSIGHTS

High and VIP customers make up a significantly larger share when using total net dollars compared to 12‑month spending.

This suggests customers accumulate more value over longer time horizons, even if recent activity is lower.

The recency scatterplot shows that high‑value customers are distributed across many recency ranges, indicating long‑term loyalty rather than short‑term bursts.

-----------------------------------------------------------------------------------------------------------------------------------------------
HOW TO RUN THE PROJECT:

Clone the repository

Ensure Python 3.10+ is installed

Install required libraries:

bash
pip install pandas numpy matplotlib seaborn
Run the analysis script:

bash
python scripts/spending_tiers_total_net.py
View generated charts in the /images folder.
