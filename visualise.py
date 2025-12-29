import pandas as pd
import matplotlib.pyplot as plt

# Load the cleaned summary statistics CSV
df_summary = pd.read_csv("likert_summary_statistics.csv")

# Add item ids
df_summary = df_summary.copy()
df_summary["item_id"] = range(1, len(df_summary) + 1)

# Define conceptual items
concept_items = {
    1: "Supports emotional well-being",
    2: "Laughter/facial expressions are meaningful",
    9: "Humour is engaging in wellness",
    10: "Would recommend the app",
}

# Filter and map labels
df_concept = df_summary[df_summary["item_id"].isin(concept_items.keys())].copy()
df_concept["Description"] = df_concept["item_id"].map(concept_items)

# Vertical bar chart
plt.figure(figsize=(10, 6))
plt.bar(df_concept["Description"], df_concept["Agree %"], color="skyblue")
plt.ylabel("Percentage of Agreement (%)")
plt.title("User Agreement on Conceptual Value of LaughSense (Q1, Q2, Q9, Q10)")
plt.ylim(0, 100)
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.xticks(rotation=15)
plt.tight_layout()
plt.show()
