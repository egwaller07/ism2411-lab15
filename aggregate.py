
# ISM2411 Lab 15 - Aggregate & Chart
# Author: Elijah Waller

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import os

os.makedirs("charts", exist_ok=True)

df = pd.read_csv(
    "data/clean_sales.csv",
    parse_dates=["order_date"]
)

print("Dataset shape:", df.shape)

# ==========================================
# Q1 - Revenue by Region
# ==========================================

region_revenue = df.groupby("region")["revenue"].sum().reset_index()

region_revenue = region_revenue.sort_values(
    "revenue", ascending=False
)

print("\nQ1 - Revenue by Region")
print(region_revenue.to_string(index=False))

# Business question:
# Which region generates the most revenue.
# A bar chart makes it easy to compare regions.
# Finding: South-$575,322.98

plt.figure(figsize=(10, 6))

sns.barplot(
    data=region_revenue,
    x="region",
    y="revenue",
    hue="region",
    palette="Blues_r",
    legend=False
)

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.ticklabel_format(style="plain", axis="y")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

# ==========================================
# Q2 - Monthly Revenue Trend
# ==========================================

df["month"] = df["order_date"].dt.month

monthly_revenue = df.groupby("month")["revenue"].sum()

monthly_revenue = monthly_revenue.reindex(
    range(1, 13), fill_value=0
)

print("\nQ2 - Monthly Revenue")
print(monthly_revenue)

peak_month = monthly_revenue.idxmax()
peak_revenue = monthly_revenue.max()
average_month = monthly_revenue.mean()

percent_above = (
    (peak_revenue - average_month)
    / average_month * 100
)

print("Peak month:", peak_month)
print(f"Peak revenue: ${peak_revenue:,.2f}")
print(f"Average monthly revenue: ${average_month:,.2f}")
print(f"Percent above average: {percent_above:.2f}%")

# Business question:
# How does revenue change throughout the year?
# A line chart shows changes over time.
# Finding: December-$198,798.23 is the highest month and it changes 31.21%.

plt.figure(figsize=(10, 6))

plt.plot(
    monthly_revenue.index,
    monthly_revenue.values,
    marker="o",
    color="darkblue",
    linewidth=2
)

plt.title("Monthly Revenue Trend - 2025")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")

plt.xticks(
    range(1, 13),
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
     "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
)

plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

# ==========================================
# Q3 - Order Revenue Distribution
# ==========================================

mean_revenue = df["revenue"].mean()
median_revenue = df["revenue"].median()

print("\nQ3 - Order Revenue Distribution")
print(f"Mean revenue: ${mean_revenue:,.2f}")
print(f"Median revenue: ${median_revenue:,.2f}")

# Business question:
# How is revenue distributed across individual orders?
# A histogram shows the frequency of order values.
# Finding: The mean value is 388.99 dollars and the median is 143 dollars..

plt.figure(figsize=(10, 6))

plt.hist(
    df["revenue"],
    bins=20,
    color="steelblue",
    edgecolor="black"
)

plt.axvline(
    mean_revenue,
    color="red",
    linestyle="--",
    label=f"Mean: ${mean_revenue:,.2f}"
)

plt.axvline(
    median_revenue,
    color="green",
    linestyle="--",
    label=f"Median: ${median_revenue:,.2f}"
)

plt.title("Distribution of Order Revenue")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.legend()
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()

# ==========================================
# Q4 - Custom Business Question
# ==========================================

# Suggested business question:
# Which product category has the highest
#order revenue. 
#
# A horizontal bar chart makes it easy to
# compare categories and read category names.
#Findings: Eletronics-$1,022.05

Finding: Add the highest category here.

category_revenue = df.groupby(
    "product_category"
)["revenue"].mean().sort_values()

print("\nQ4 - Average Revenue by Product Category")
print(category_revenue)

plt.figure(figsize=(10, 6))

plt.barh(
    category_revenue.index,
    category_revenue.values,
    color="teal"
)

plt.title("Average Order Revenue by Product Category")
plt.xlabel("Average Order Revenue ($)")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

# ==========================================
# EXERCISE 5 - Seaborn
# ==========================================

# Q1 uses a Seaborn barplot instead of plt.bar().
# Seaborn can use DataFrame column names directly
# and provides built-in color palettes.
# Add an observation about the visual difference.

# ==========================================
# EXERCISE 6 - Multiple Aggregations
# ==========================================

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
)

region_summary["average_order_value"] = (
    region_summary["total_revenue"]
    / region_summary["order_count"]
)

region_summary = region_summary.round(2)

print("\nExercise 6 - Regional Summary")
print(region_summary)

print(
    "\nRegion with most orders:",
    region_summary["order_count"].idxmax()
)

print(
    "Region with highest average order value:",
    region_summary["average_order_value"].idxmax()
)

# Finding:
# Region with the most orders:South
# Region with the highest average order value:North

# ==========================================
# EXERCISE 7 - Documentation
# ==========================================

# Business questions and chart selection explanations
# are included above each chart.

# ==========================================
# SELF-ASSESSMENT
# ==========================================

# 1. Can each chart be understood within 10 seconds?
# Answer: Yes, each chart has clear labels and simple layouts so you can read the main pattern in under 10 seconds.

# 2. Write a sentence explaining the results of
# each of the three required charts using numbers.
# Q1: The South has the highest revenue at $575,322.98, while the East has the lowest known regional revenue at $296,714.51.
# Q2: Monthly revenue peaks in month 12 at $198,798.23, which is 31.21% above the $151,510.77 monthly average.
# Q3: Order revenue has a mean of $388.99 and a median of $143.00 across 4,674 orders, showing a few large orders pull the average up.

# 3. What part of this lab was difficult or unclear?
# Answer: Making sure the groupby aggregations and chart labels matched the right columns was a little tricky at first.
print("\nAll four charts saved successfully.")
print("LAB 15 COMPLETE")
