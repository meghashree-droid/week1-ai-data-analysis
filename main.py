import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ----------------------------------------------------
# Graph Style
# ----------------------------------------------------
plt.style.use("ggplot")
sns.set_theme(style="whitegrid")

# ----------------------------------------------------
# Load Dataset
# ----------------------------------------------------
df = pd.read_csv("dataset/housing.csv")

print("=" * 60)
print("AI DATA ANALYSIS & VISUALIZATION")
print("=" * 60)

# ----------------------------------------------------
# Display Dataset
# ----------------------------------------------------
print("\nFirst 5 Rows of Dataset:")
print(df.head())

print("\nDataset Information:")
df.info()

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nData Types:")
print(df.dtypes)

print("\nStatistical Summary:")
print(df.describe())

# ----------------------------------------------------
# Missing Values
# ----------------------------------------------------
print("\nMissing Values:")
print(df.isnull().sum())

# Fill missing values
df["total_bedrooms"] = df["total_bedrooms"].fillna(
    df["total_bedrooms"].mean()
)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# ----------------------------------------------------
# Data Preprocessing
# ----------------------------------------------------
df = pd.get_dummies(df, columns=["ocean_proximity"])

# Save cleaned dataset
df.to_csv("output/cleaned_data.csv", index=False)

# ----------------------------------------------------
# Statistical Analysis
# ----------------------------------------------------
print("\nMean:")
print(df.mean(numeric_only=True))

print("\nMedian:")
print(df.median(numeric_only=True))

print("\nMode:")
print(df.mode().iloc[0])

print("\nStandard Deviation:")
print(df.std(numeric_only=True))

print("\nMinimum Values:")
print(df.min(numeric_only=True))

print("\nMaximum Values:")
print(df.max(numeric_only=True))

print("\nVariance:")
print(df.var(numeric_only=True))

# ----------------------------------------------------
# Histogram
# ----------------------------------------------------
plt.figure(figsize=(8, 5))
plt.hist(df["median_house_value"], bins=30, edgecolor="black")
plt.title("Distribution of Median House Value")
plt.xlabel("Median House Value")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("charts/histogram.png")
plt.close()

# ----------------------------------------------------
# Correlation Heatmap
# ----------------------------------------------------
plt.figure(figsize=(14, 10))
sns.heatmap(
    df.corr(numeric_only=True),
    annot=True,
    cmap="coolwarm",
    linewidths=0.5
)
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("charts/correlation.png")
plt.close()

# ----------------------------------------------------
# Box Plot
# ----------------------------------------------------
plt.figure(figsize=(8, 5))
sns.boxplot(x=df["median_income"])
plt.title("Median Income Box Plot")
plt.tight_layout()
plt.savefig("charts/boxplot.png")
plt.close()

# ----------------------------------------------------
# Scatter Plot
# ----------------------------------------------------
plt.figure(figsize=(8, 5))
plt.scatter(
    df["median_income"],
    df["median_house_value"],
    alpha=0.5
)
plt.title("Median Income vs House Value")
plt.xlabel("Median Income")
plt.ylabel("Median House Value")
plt.tight_layout()
plt.savefig("charts/scatter.png")
plt.close()

# ----------------------------------------------------
# Pair Plot
# ----------------------------------------------------
pairplot = sns.pairplot(
    df[
        [
            "median_income",
            "housing_median_age",
            "median_house_value",
        ]
    ]
)

pairplot.fig.suptitle("Pair Plot", y=1.02)
pairplot.savefig("charts/pairplot.png")
plt.close("all")

# ----------------------------------------------------
# Pie Chart
# ----------------------------------------------------
original_df = pd.read_csv("dataset/housing.csv")

ocean_counts = original_df["ocean_proximity"].value_counts()

plt.figure(figsize=(7, 7))
plt.pie(
    ocean_counts,
    labels=ocean_counts.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Ocean Proximity Distribution")
plt.tight_layout()
plt.savefig("charts/piechart.png")
plt.close()

# ----------------------------------------------------
# Bar Chart
# ----------------------------------------------------
plt.figure(figsize=(9, 5))
sns.barplot(
    x=ocean_counts.index,
    y=ocean_counts.values
)
plt.xticks(rotation=20)
plt.xlabel("Ocean Proximity")
plt.ylabel("Number of Houses")
plt.title("Ocean Proximity Count")
plt.tight_layout()
plt.savefig("charts/bargraph.png")
plt.close()

# ----------------------------------------------------
# Generate Report Automatically
# ----------------------------------------------------
with open("report.txt", "w") as file:
    file.write("AI DATA ANALYSIS REPORT\n")
    file.write("=" * 50 + "\n\n")

    file.write("Project: AI Data Analysis & Visualization\n\n")

    file.write(f"Dataset Shape: {df.shape}\n\n")

    file.write("Columns:\n")
    for column in df.columns:
        file.write(f"- {column}\n")

    file.write("\n\nSummary Statistics:\n")
    file.write(df.describe().to_string())

    file.write("\n\nConclusion:\n")
    file.write(
        "The California Housing dataset was successfully cleaned, "
        "preprocessed, analyzed, and visualized. "
        "Multiple statistical measures and graphical insights were generated."
    )

# ----------------------------------------------------
# Success Message
# ----------------------------------------------------
print("\n" + "=" * 60)
print("AI DATA ANALYSIS & VISUALIZATION COMPLETED SUCCESSFULLY!")
print("=" * 60)
print("✓ Cleaned dataset saved in : output/cleaned_data.csv")
print("✓ Charts saved in          : charts/")
print("✓ Report generated         : report.txt")
print("=" * 60)