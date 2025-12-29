import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import f_oneway, skew
import numpy as np

# Load cleaned data (update the filename as needed)
df = pd.read_csv("likert_cleaned_data.csv")

# Keep only numeric columns
df_numeric = df.select_dtypes(include=['number'])

# Calculate the average Likert score for each respondent
df["average_score"] = df_numeric.mean(axis=1)

# Prepare x range for smooth KDE curve
x_vals = np.linspace(df["average_score"].min(), df["average_score"].max(), 200)

# Plot
plt.figure(figsize=(12, 6))

# Histogram
sns.histplot(df["average_score"], kde=False, stat="density", bins=10, color='skyblue', edgecolor='black', label='Histogram')

# KDE (smoothed curve for skewness)
sns.kdeplot(df["average_score"], bw_adjust=0.5, color='red', label='Skewness Curve', linewidth=2)

# Labels and title
plt.xlabel("Average Likert Score per Respondent")
plt.ylabel("Density")
plt.title("Distribution and Skewness of Responses")
plt.legend()

plt.tight_layout()
plt.show()

# Calculate F-statistic across all questions (one-way ANOVA)
f_stat, p_value = f_oneway(*[df[col].dropna() for col in df_numeric.columns])

# Skewness of average scores
skew_val = skew(df["average_score"].dropna())

# Output
print(f"F-statistic: {f_stat:.3f}")
print(f"P-value: {p_value:.5f}")
print(f"Skewness of average scores: {skew_val:.3f}")
