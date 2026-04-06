# Goal: Create a spending tier list for total net dollars 

import pandas as pd 
import numpy as np


# 1. SPENDING TIER LIST - determine the number of members in each group and percentages of totals

# Load the file into the program

df = pd.read_csv('C:\\Users\\logan.b\\Desktop\\Stauer Associate Circulation Manager Files\\Final_Mailing_List.csv'
)

# View/check the data 

df.head(5)

df.shape # Column and row numbers look good

TOTAL_CUSTOMERS = 74748


# Use the cut function in pandas to create a dataframe that sorts rows into 'bins' based on edge points


bins = [0, 50, 100, 500, 3000] 

labels = ['Low', 'Medium', 'High', 'Vip']

spending_tiers = pd.cut(
    x=df['total_net_dollars_clean'], 
    bins = bins, 
    labels = labels)

tier_members = spending_tiers.value_counts() # Get the total number of members in each category

# Low 15325


# Medium 26921


# High 19536


# VIP 12966


# Get value percentages and create new label names 

High_Percentage = 19536 / TOTAL_CUSTOMERS

VIP_Percentage = 12966 / TOTAL_CUSTOMERS

def is_what_percentage_of(num_a, num_b):
    return (num_a / num_b) * 100

Low_label = 'Low ' + str(round(is_what_percentage_of(15325, TOTAL_CUSTOMERS), 0)) + ' %'

Medium_label = 'Medium ' + str(round(is_what_percentage_of(26921, TOTAL_CUSTOMERS), 0)) + ' %' 

High_label = 'High ' + str(round(is_what_percentage_of(19536, TOTAL_CUSTOMERS), 0)) + ' %' 

VIP_label = 'VIP ' + str(round(is_what_percentage_of(12966, TOTAL_CUSTOMERS), 0)) + ' %' 


# 2. PIE CHART - Show the distribution of spending tiers 

import matplotlib.pyplot as plt 


y = tier_members

plt.pie(y)
mylabels = [Low_label, Medium_label, High_label, VIP_label]

plt.pie(y, labels = mylabels, startangle= 90,)
plt.legend(title = 'Spending Tiers:')
plt.show()
# 3. INSIGHTS AND ANALYSIS

# The percentage of High and VIP customers is much greater when taking the total net value field, than the last 12 months field.

# This suggests that customers spend more over a greater time period.