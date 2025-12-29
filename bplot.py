import pandas as pd
import matplotlib.pyplot as plt

# Load the summary statistics CSV file
df = pd.read_csv("likert_summary_statistics.csv")

# Clean column names if necessary (remove extra whitespace)
df.columns = df.columns.str.strip()

# Extract needed columns
descriptions = df["Item"].str.extract(r"\d+\.\s+(.*)")[0]  # Extract just the question text
means = df["Mean"]
stds = df["Std Dev"]

# Create the bar chart with error bars
plt.figure(figsize=(12, 6))
plt.bar(range(len(means)), means, yerr=stds, color='lightcoral', capsize=5)
plt.xticks(range(len(descriptions)), descriptions, rotation=45, ha='right', fontsize=9)
plt.ylabel("Mean Likert Score (1–5)")
plt.ylim(0, 5)
plt.title("User Responses Across All Likert Items with Standard Deviation")
plt.tight_layout()
plt.grid(axis="y", linestyle="--", alpha=0.5)

# Show the chart
plt.show()
