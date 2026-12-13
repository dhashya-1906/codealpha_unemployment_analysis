import pandas as pd

# Load datasets
df1 = pd.read_csv("Unemployment in India.csv")
df2 = pd.read_csv("Unemployment_Rate_upto_11_2020.csv")

# Remove extra spaces from column names
df1.columns = df1.columns.str.strip()
df2.columns = df2.columns.str.strip()

# Remove completely empty rows
df1.dropna(how="all", inplace=True)
df2.dropna(how="all", inplace=True)

# Remove rows missing important information
df1.dropna(subset=["Region", "Date"], inplace=True)
df2.dropna(subset=["Region", "Date"], inplace=True)

# Convert dates
df1["Date"] = pd.to_datetime(
    df1["Date"], dayfirst=True
)
df2["Date"] = pd.to_datetime(
    df2["Date"], dayfirst=True
)

print("UNEMPLOYMENT ANALYSIS")
print("======================")

print("\nFirst Dataset Shape:", df1.shape)
print("\nSecond Dataset Shape:", df2.shape)

print("\nFirst Dataset:")
print(df1.head())

print("\nSecond Dataset:")
print(df2.head())

print("\nMissing Values:")
print(df1.isnull().sum())

print("\nData Cleaning Completed Successfully!")
# ==============================
# DATA VISUALIZATION
# ==============================

import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")

# Graph 1: Average Unemployment Rate by Region

region_data = df1.groupby("Region")[
    "Estimated Unemployment Rate (%)"
].mean().sort_values(ascending=False)

plt.figure(figsize=(12, 6))
region_data.plot(kind="bar", color="skyblue")

plt.title("Average Unemployment Rate by Region")
plt.xlabel("Region")
plt.ylabel("Unemployment Rate (%)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("unemployment_by_region.png")
plt.show()


# Graph 2: Monthly Unemployment Trend

monthly_data = df1.groupby("Date")[
    "Estimated Unemployment Rate (%)"
].mean()

plt.figure(figsize=(12, 6))
monthly_data.plot(kind="line", marker="o", color="red")

plt.title("Monthly Unemployment Rate Trend")
plt.xlabel("Date")
plt.ylabel("Unemployment Rate (%)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("monthly_unemployment_trend.png")
plt.show()

print("Both graphs created successfully!")
# Monthly Unemployment Trend

monthly_data = df1.groupby("Date")[
    "Estimated Unemployment Rate (%)"
].mean()

plt.figure(figsize=(12, 6))
plt.plot(monthly_data.index, monthly_data.values,
         marker="o", color="red")

plt.title("Monthly Unemployment Rate Trend")
plt.xlabel("Date")
plt.ylabel("Unemployment Rate (%)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

print("Monthly graph completed!")
# ==============================
# COVID-19 IMPACT ANALYSIS
# ==============================

# Create a copy of second dataset
covid_df = df2.copy()

# Separate pre-COVID and COVID periods
covid_df["Period"] = covid_df["Date"].apply(
    lambda date: "Before COVID-19"
    if date.month <= 2 else "During COVID-19"
)

# Calculate average unemployment rate
covid_impact = covid_df.groupby("Period")[
    "Estimated Unemployment Rate (%)"
].mean()

print("\nCOVID-19 IMPACT ANALYSIS")
print("========================")
print(covid_impact)

# Create comparison graph
plt.figure(figsize=(9, 5))

covid_impact.plot(
    kind="bar",
    color=["skyblue", "orange"]
)

plt.title("COVID-19 Impact on Unemployment Rate")
plt.xlabel("Period")
plt.ylabel("Average Unemployment Rate (%)")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("covid_impact_analysis.png")
plt.show()

print("COVID-19 Impact Analysis Completed!")
# ==============================
# FINAL PROJECT SUMMARY
# ==============================

print("\n================================")
print("     PROJECT FINAL SUMMARY")
print("================================")

print("\n1. Total records in Dataset 1:", len(df1))
print("2. Total records in Dataset 2:", len(df2))

print("\n3. Region with Highest Unemployment:")
print(region_data.idxmax())

print("\n4. Region with Lowest Unemployment:")
print(region_data.idxmin())

print("\n5. Average Unemployment Rate:")
print(round(df1["Estimated Unemployment Rate (%)"].mean(), 2), "%")

print("\n6. COVID-19 Period Comparison:")
print(covid_impact)

print("\nPROJECT COMPLETED SUCCESSFULLY!")