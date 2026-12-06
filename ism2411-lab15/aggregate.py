# Assessment Questions
# Yes they could find the main findings if they looked at my chart for 10 seconds. Maybe in the titles I can add what the winner region is.
# South drove $655,449.95 in total revenue, which is 29.0% above the regional average of $508,230.23. Monthly revenue peaked in month 8 at $242,000, which is 42,8% above the monthly average of $169,410.08. Order sizes are heavily skewed with extreme outliers that are going up to $60,000, meaning the mean order size ($433) is pulled much higher than the median, so a business analyst should use the median to represent a typical order.
# Analyzing data is a little unclear.
import pandas as pd

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

print(df.head()) # top 5 rows

print(df.groupby("region")["revenue"].sum().reset_index()) # group by region and summing


df["month"] = df["order_date"].dt.month

print(df["month"])


by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()
by_region["aov"] = by_region["revenue"] / by_region["order_id"]

print(by_region.sort_values("aov", ascending=False))
# south region most orders. West highest aov
by_region = (df.groupby("region")["revenue"].sum().reset_index()
             .sort_values("revenue", ascending=False))
print(by_region)
import seaborn as sns
import matplotlib.pyplot as plt
plt.figure(figsize=(8,5))
sns.barplot(data=by_region, x="region", y="revenue", hue="region", palette="viridis", legend=False)
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region_sns.png", dpi=150)
plt.show()
# compared to the matplotlib, sns accepts the dataframe directly and automatically applied a cohesive color palette and subtle styling with less manual formating code.
import matplotlib.pyplot as plt

plt.figure(figsize=(10,6))
plt.bar(by_region["region"], by_region["revenue"], color="#fbbf24")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue (&)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()
# South 6554429.66

monthly = df.groupby("month")["revenue"].sum().reset_index()
plt.figure(figsize=(10,5))
plt.plot(monthly["month"], monthly["revenue"], marker="o", linewidth=2, color="#60a5fa")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.show()

# december 4697

plt.figure(figsize=(10,5))
plt.hist(df["revenue"], bins=20, color="#34d399", edgecolor="black")
plt.title("Revenue Distribution")
plt.xlabel("Revenue ($)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("charts/q3_revenue_distribution.png", dpi=150)
plt.show()

# Which region has the highest average order value, and how does it compare to the others

avg_order = df.groupby("region")["revenue"].mean().reset_index().sort_values(by="revenue", ascending=False)

plt.figure(figsize=(8,5))
plt.bar(avg_order["region"], avg_order["revenue"], color="#60a5fa")
plt.title("Average Order Value by Region")
plt.xlabel("Region")
plt.ylabel("Average Order Value ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/q4_avg_order_value.png", dpi=150)
plt.show()

print(avg_order)

