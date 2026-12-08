
# ISM2411 Lab 15 — Aggregate & Chart — Capstone Warm-up
# Name: Kirill Levchuk

# Imports
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

# ==========================================
# EXERCISE 1 — Q1: Revenue by Region
# Business question: Which region generates the most revenue?
# ==========================================

revenue_by_region = df.groupby("region")["revenue"].sum().reset_index()
revenue_by_region = revenue_by_region.sort_values("revenue", ascending=False)

print("Q1 Revenue by Region:")
print(revenue_by_region)

plt.figure(figsize=(9, 5))
plt.bar(revenue_by_region["region"], revenue_by_region["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

top_region = revenue_by_region.iloc[0]
print(f"{top_region['region']} generated the most revenue at ${top_region['revenue']:,.2f}.")

# ==========================================
# EXERCISE 2 — Q2: Monthly Revenue Trend
# Business question: Which month generates the most revenue?
# ==========================================

df["month"] = df["order_date"].dt.month

monthly_revenue = df.groupby("month")["revenue"].sum().reindex(range(1, 13), fill_value=0)

print("\nQ2 Monthly Revenue:")
print(monthly_revenue)

plt.figure(figsize=(10, 5))
plt.plot(monthly_revenue.index, monthly_revenue.values, marker="o", color="green")
plt.xticks(range(1, 13))
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

peak_month = monthly_revenue.idxmax()
average_monthly_revenue = monthly_revenue.mean()
percentage_above_average = ((monthly_revenue.max() - average_monthly_revenue) / average_monthly_revenue) * 100

print(f"Month {peak_month} was the peak month, {percentage_above_average:.2f}% above average.")

# ==========================================
# EXERCISE 3 — Q3: Order Size Distribution
# Business question: How are order values distributed?
# ==========================================

print("\nQ3 Order Size Distribution:")
print("Median:", df["revenue"].median())
print("Mean:", df["revenue"].mean())

plt.figure(figsize=(9, 5))
plt.hist(df["revenue"], bins=20, color="orange", edgecolor="black")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()

# The distribution's skewness is evaluated by comparing the mean and median.
if df["revenue"].skew() > 0.5:
    print("The distribution is right-skewed. The median is more representative because high-value orders pull up the mean.")
elif df["revenue"].skew() < -0.5:
    print("The distribution is left-skewed. The median is more representative because low-value orders pull down the mean.")
else:
    print("The distribution is approximately symmetric. The mean and median are both useful measures.")


# ==========================================
# EXERCISE 4 — Q4: Revenue by Product Category
# Business question: Which product category generates the most revenue?
# A bar chart is appropriate because it compares revenue across categories.
# ==========================================

category_revenue = df.groupby("product_category")["revenue"].sum().reset_index()
category_revenue = category_revenue.sort_values("revenue", ascending=False)

print("\nQ4 Revenue by Product Category:")
print(category_revenue)

plt.figure(figsize=(10, 5))
plt.bar(category_revenue["product_category"], category_revenue["revenue"], color="purple")
plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()


# ==========================================
# EXERCISE 5 — Seaborn Version of Q1
# ==========================================

plt.figure(figsize=(9, 5))
sns.barplot(data=revenue_by_region, x="region", y="revenue", color="cornflowerblue")
plt.title("Total Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

# Seaborn creates an attractive chart with less styling code than matplotlib.

# ==========================================
# EXERCISE 6 — Multiple Aggregations
# ==========================================

region_stats = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count")
).reset_index()

region_stats["average_order_value"] = region_stats["total_revenue"] / region_stats["order_count"]

print("\nQ6 Multiple Aggregations:")
print(region_stats)

most_orders = region_stats.loc[region_stats["order_count"].idxmax()]
highest_aov = region_stats.loc[region_stats["average_order_value"].idxmax()]

# The region with the most orders is identified separately from the region with the highest average order value.
print(f"Most orders: {most_orders['region']}")
print(f"Highest average order value: {highest_aov['region']}")

# ==========================================
# EXERCISE 7 — Notebook Tidy-Up
# Using a Python script, section comment blocks appear before each chart.
# ==========================================

# ==========================================
# SELF-ASSESSMENT
# ==========================================

# 1. The charts use clear titles, axis labels, and appropriate chart types.
# They make the main business findings easier to understand.

# 2. Q1: The top region generated the highest total revenue.
# Q2: The peak month generated the most revenue and was above the monthly average.
# Q3: The histogram shows the distribution of order revenue and helps identify typical order size.

# 3. The most difficult part was grouping and aggregating the data,
# interpreting the results, and creating charts. This lab helped prepare
# me for the longer capstone project.
