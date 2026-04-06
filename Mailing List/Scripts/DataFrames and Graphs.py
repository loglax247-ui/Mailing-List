# ============================================
# 1. LOAD & VALIDATE DATA
# ============================================

# Import python libraries `numpy` and `pandas`. numpy is for working with numbers using Python.

import numpy as np
import pandas as pd

# Load the file into the program and preview

df = pd.read_csv('C:\\Users\\logan.b\\Desktop\\Stauer Associate Circulation Manager Files\\Final_Mailing_List.csv'
)
(df.head())

# Make sure that everything was loaded in properly (columns and rows)

(df.shape)

# Print the column names to confirm that the header names on the table are correct

(list(df.columns)) 


# ============================================
# 2. RFM CALCULATIONS
# ============================================


# ============================================
# 3. VISUALIZATIONS
# ============================================
import random
import os
# Create a /figures folder if it doesn't already exist
os.makedirs("figures", exist_ok=True)

# for visualizations
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.pyplot as plt

#import squarify
import seaborn as sns

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# 1. TOP 40 CUSTOMERS BAR CHART

# Top_40_Spenders = df.nlargest(40, "dollars_spent_last_12_months_clean")

# plt.figure(figsize=(12,6))

# Top_40_Spenders.plot(
#     x="customer_id_clean",   # or whatever your ID column is called
#     y="dollars_spent_last_12_months_clean",
#     kind="bar",
#     color="teal",
#     title="Top 40 Customers by Amount Spent [12 Months]",
#     ylabel="Dollars Spent [Last 12 Months]"
# )

# plt.xticks(rotation=45, ha='right')
# plt.tight_layout()
# plt.savefig("figures/Bar_chart.png", dpi=300, bbox_inches='tight')

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# 2. SPENDING TIERS BAR CHART

# Divide dollars_spent_last_12_months_clean into spending tiers

# tiers = pd.cut(
#     x=df['dollars_spent_last_12_months_clean'], 
#     bins=[0, 50, 100, 500, 3000], 
#     labels=['Low 29%', 'Medium 41%', 'High 26%', 'VIP 4%',],
#     )

# tier_members = tiers.value_counts()

# print(tier_members)

# plt.figure(figsize=(12,6))

# tier_members.plot(
#     x="Spending Tiers [Past 12 Months]", 
#     y="Number of Customers",
#     kind="pie",
#     color="gold",
#     title="Spending Tiers [12 Months]",
# )

# plt.xticks(rotation=45, ha='right')
# plt.tight_layout()
# plt.savefig("figures/Tiers_chart.png", dpi=300, bbox_inches='tight')

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#3. SPENDING TIER VS RECENCY SCATTERPLOT

# Make sure spend_tier exists
df['spend_tier'] = pd.cut(
    x=df['dollars_spent_last_12_months_clean'], 
    bins=[0, 50, 100, 500, 3000], 
    labels=['Low 29%', 'Medium 41%', 'High 26%', 'VIP 4%']
)

# Combined dataframe
combined = df[['months_since_last_purchase_clean',
               'dollars_spent_last_12_months_clean',
               'spend_tier']].copy()


#Remove null values
combined = combined.dropna(subset=['spend_tier'])

# Explicit color mapping
tier_colors = {
    'Low 29%': 'purple',
    'Medium 41%': 'blue',
    'High 26%': 'green',
    'VIP 4%': 'gold'
}

# Convert spend_tier to plain strings FIRST
tiers_as_str = combined['spend_tier'].astype(str)

# Now map to colors
point_colors = [tier_colors[t] for t in tiers_as_str]


fig, ax = plt.subplots(figsize=(12, 6))

scatter = ax.scatter(
    combined['months_since_last_purchase_clean'],
    combined['dollars_spent_last_12_months_clean'],
    c=point_colors,   # now valid
    s=12,
    alpha=0.4
)

# Horizontal jitter on X only
offsets = scatter.get_offsets()
jitter = np.random.uniform(-0.15, 0.15, size=len(offsets))
offsets[:, 0] = offsets[:, 0] + jitter
scatter.set_offsets(offsets)

# Labels + title
ax.set_title('Spending Tier vs Recency (Scatter Plot)')
ax.set_xlabel('Months Since Last Purchase')
ax.set_ylabel('Dollars Spent (Last 12 Months)')

# Legend built from the same mapping
handles = []
for label, color in tier_colors.items():
    handles.append(
        plt.Line2D([], [], marker='o', linestyle='', color=color, label=label)
    )

ax.legend(handles=handles, title='Spending Tier')

plt.tight_layout()
plt.savefig("figures/scatterplot.png", dpi=300, bbox_inches='tight')


# ============================================
# 4. INSIGHTS & NOTES
# ============================================
