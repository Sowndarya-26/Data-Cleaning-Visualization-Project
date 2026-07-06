import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("sales_data.csv")

print("Original Dataset")
print(df)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Fill missing values
df["Sales"] = df["Sales"].fillna(df["Sales"].mean())
df["Profit"] = df["Profit"].fillna(df["Profit"].mean())

# Remove duplicates
df = df.drop_duplicates()

# Detect outliers
Q1 = df["Sales"].quantile(0.25)
Q3 = df["Sales"].quantile(0.75)
IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = df[(df["Sales"] < lower) | (df["Sales"] > upper)]

print("\nOutliers:")
print(outliers)

# Bar Chart
plt.figure(figsize=(6,4))
sns.barplot(x="Category", y="Sales", data=df)
plt.title("Average Sales by Category")
plt.savefig("bar_chart.png")
plt.show()

# Count Plot
plt.figure(figsize=(6,4))
sns.countplot(x="Region", data=df)
plt.title("Orders by Region")
plt.savefig("count_plot.png")
plt.show()

# Box Plot
plt.figure(figsize=(6,4))
sns.boxplot(y="Sales", data=df)
plt.title("Sales Outliers")
plt.savefig("box_plot.png")
plt.show()

# Scatter Plot
plt.figure(figsize=(6,4))
sns.scatterplot(x="Sales", y="Profit", hue="Category", data=df)
plt.title("Sales vs Profit")
plt.savefig("scatter_plot.png")
plt.show()

print("\nCleaned Dataset:")
print(df)