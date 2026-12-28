import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load cleaned BuildRight dataset
df = pd.read_excel("cleaned_construction_dataset.xlsx")

# Create output folder
os.makedirs("week2_day1_charts", exist_ok=True)

# Professional Seaborn theme
sns.set_theme(style="whitegrid", palette="deep")

# 1. Line Chart - Actual Cost by Project
plt.figure(figsize=(10, 5))
plt.plot(df["project_id"], df["actual_cost_inr"], marker="o")
plt.title("Actual Cost Trend Across Projects")
plt.xlabel("Project ID")
plt.ylabel("Actual Cost (INR)")
plt.tight_layout()
plt.savefig("week2_day1_charts/line_chart.png")
plt.close()

# 2. Bar Chart - Average Actual Cost by Region
plt.figure(figsize=(9, 5))
sns.barplot(data=df, x="region", y="actual_cost_inr", errorbar=None)
plt.title("Average Actual Cost by Region")
plt.xlabel("Region")
plt.ylabel("Average Actual Cost (INR)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("week2_day1_charts/bar_chart.png")
plt.close()

# 3. Scatter Chart - Planned Budget vs Actual Cost
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="planned_budget_inr", y="actual_cost_inr")
plt.title("Planned Budget vs Actual Cost")
plt.xlabel("Planned Budget (INR)")
plt.ylabel("Actual Cost (INR)")
plt.tight_layout()
plt.savefig("week2_day1_charts/scatter_chart.png")
plt.close()

# 4. Histogram - Cost Overrun Distribution
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="cost_overrun_pct", bins=15, kde=True)
plt.title("Distribution of Project Cost Overruns")
plt.xlabel("Cost Overrun (%)")
plt.ylabel("Number of Projects")
plt.tight_layout()
plt.savefig("week2_day1_charts/histogram.png")
plt.close()

# 5. Box Plot - Cost Overrun Variation
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, y="cost_overrun_pct")
plt.title("Variation in Project Cost Overruns")
plt.ylabel("Cost Overrun (%)")
plt.tight_layout()
plt.savefig("week2_day1_charts/box_plot.png")
plt.close()

# 6. Pie Chart - Project Category Distribution
category_counts = df["project_type"].value_counts()
plt.figure(figsize=(8, 6))
plt.pie(
    category_counts,
    labels=category_counts.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Project Distribution by Project Type")
plt.tight_layout()
plt.savefig("week2_day1_charts/pie_chart.png")
plt.close()

print("Week 2 Day 1 visualisations completed!")
print("Total charts created: 6")
print("Charts saved in week2_day1_charts folder.")