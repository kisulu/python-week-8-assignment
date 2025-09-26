# Load the data
import pandas as pd
import matplotlib.pyplot as plt

# Load medical insurance dataset
df = pd.read_csv("metadata.csv")

# Basic info
print("Dataset shape:", df.shape)
print("\nDataset info:")
print(df.info())
print("\nMissing values:")
print(df.isnull().sum())

# --- Simple visualizations ---

# 1. Average charges by smoker status
avg_charges = df.groupby("smoker")["charges"].mean()
plt.bar(avg_charges.index, avg_charges.values, color=["skyblue", "salmon"])
plt.title("Average Charges by Smoker Status")
plt.xlabel("Smoker")
plt.ylabel("Average Charges")
plt.show()

# 2. Average charges by region
avg_region = df.groupby("region")["charges"].mean()
plt.bar(avg_region.index, avg_region.values, color="lightgreen")
plt.title("Average Charges by Region")
plt.xlabel("Region")
plt.ylabel("Average Charges")
plt.show()

# 3. Age distribution
plt.hist(df["age"], bins=15, edgecolor="black", color="orange")
plt.title("Age Distribution of Insured People")
plt.xlabel("Age")
plt.ylabel("Count")
plt.show()

# 4. Scatter plot: BMI vs Charges (colored by smoker)
colors = df["smoker"].map({"yes": "red", "no": "blue"})
plt.scatter(df["bmi"], df["charges"], c=colors, alpha=0.6)
plt.title("BMI vs Charges (Red = Smoker, Blue = Non-Smoker)")
plt.xlabel("BMI")
plt.ylabel("Charges")
plt.show()
