import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("sales_data.csv")

print(df.head())
print("\nMissing values:")
print(df.isnull().sum())
print("\nDuplicate records:", df.duplicated().sum())
#Clean the dataset
df = df.drop_duplicates()
df["Region"] = df["Region"].fillna("Unknown")
df = df.dropna(subset=["Quantity"])
df["Quantity"] = df["Quantity"].astype(int)

df.to_csv("cleaned_sales_data.csv", index=False)

print("\nCleaned records:", len(df))
print("Remaining missing values:", df.isnull().sum().sum())

# Calculate sales revenue
df["Revenue"] = df["Quantity"] * df["Unit_Price"]

print("\nTotal Revenue:", df["Revenue"].sum())
print("Total Units Sold:", df["Quantity"].sum())
print("Average Order Value:", round(np.mean(df["Revenue"]), 2))
print("Median Order Value:", np.median(df["Revenue"]))
print("Standard Deviation:", round(np.std(df["Revenue"]), 2))

print("\nRevenue by Region:")
print(df.groupby("Region")["Revenue"].sum())

# Create sales dashboard
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.to_period("M").astype(str)

fig, ax = plt.subplots(2, 2, figsize=(14, 9))
fig.suptitle("Sales Performance Dashboard",
             fontsize=22, fontweight="bold")

# Revenue by region
df.groupby("Region")["Revenue"].sum().plot(
    kind="bar", ax=ax[0, 0], color="#2563EB", rot=0)
ax[0, 0].set_title("Revenue by Region")

# Monthly sales trend
df.groupby("Month")["Revenue"].sum().plot(
    kind="line", ax=ax[0, 1], marker="o", color="#059669")
ax[0, 1].set_title("Monthly Sales Trend")

# Revenue by product
df.groupby("Product")["Revenue"].sum().sort_values().plot(
    kind="barh", ax=ax[1, 0], color="#7C3AED")
ax[1, 0].set_title("Revenue by Product")

# Category contribution
df.groupby("Category")["Revenue"].sum().plot(
    kind="pie", ax=ax[1, 1], autopct="%1.1f%%",
    colors=["#F59E0B", "#2563EB"], ylabel="")
ax[1, 1].set_title("Revenue by Category")
ax[0, 0].set_xlabel("")
ax[0, 1].set_xlabel("")
plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.savefig("sales_dashboard.png", dpi=300, bbox_inches="tight")
plt.show()

summary = pd.DataFrame({
    "Metric": [
        "Total Revenue", "Total Units Sold",
        "Average Order Value", "Median Order Value",
        "Top Product", "Top Region"
    ],
    "Value": [
        df["Revenue"].sum(),
        df["Quantity"].sum(),
        round(np.mean(df["Revenue"]), 2),
        np.median(df["Revenue"]),
        df.groupby("Product")["Revenue"].sum().idxmax(),
        df.groupby("Region")["Revenue"].sum().idxmax()
    ]
})

summary.to_csv("sales_summary.csv", index=False)
print("\nSales summary exported successfully.")