import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

# Title
st.title("Medical Insurance Cost Analysis")

# Load dataset (make sure metadata.csv is in the same folder as this script)
df = pd.read_csv("metadata.csv")

# Basic info
st.write("### Dataset Shape", df.shape)
st.write("### Data Preview")
st.write(df.head())

st.write("### Missing Values")
st.write(df.isnull().sum())

# --- Analysis Section ---

# 1. Average charges by smoker status
avg_charges = df.groupby("smoker")["charges"].mean()

fig1, ax1 = plt.subplots()
ax1.bar(avg_charges.index, avg_charges.values, color=["skyblue", "salmon"])
ax1.set_title("Average Charges by Smoker Status")
ax1.set_xlabel("Smoker")
ax1.set_ylabel("Average Charges")
st.pyplot(fig1)

# 2. Average charges by region
avg_region = df.groupby("region")["charges"].mean()

fig2, ax2 = plt.subplots()
ax2.bar(avg_region.index, avg_region.values, color="lightgreen")
ax2.set_title("Average Charges by Region")
ax2.set_xlabel("Region")
ax2.set_ylabel("Average Charges")
st.pyplot(fig2)

# 3. Age distribution
fig3, ax3 = plt.subplots()
ax3.hist(df["age"], bins=15, edgecolor="black", color="orange")
ax3.set_title("Age Distribution of Insured People")
ax3.set_xlabel("Age")
ax3.set_ylabel("Count")
st.pyplot(fig3)

# 4. Scatter plot: BMI vs Charges (colored by smoker)
fig4, ax4 = plt.subplots()
colors = df["smoker"].map({"yes": "red", "no": "blue"})
ax4.scatter(df["bmi"], df["charges"], c=colors, alpha=0.6)
ax4.set_title("BMI vs Charges (Red = Smoker, Blue = Non-Smoker)")
ax4.set_xlabel("BMI")
ax4.set_ylabel("Charges")
st.pyplot(fig4)
