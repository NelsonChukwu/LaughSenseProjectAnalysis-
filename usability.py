import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Create the Likert response data
likert_data = {
    "Item": [
        "Comfort recording face (Q4)",
        "Trust in data protection (Q5)",
        "Ease of core features (Q6)",
        "Reliability of mood inference (Q7)",
        "Usability across skill levels (Q8)"
    ],
    "Strongly Disagree": [0, 0, 0, 0, 0],
    "Disagree": [0, 1, 1, 1, 1],
    "Neutral": [0, 0, 0, 0, 0],
    "Agree": [2, 3, 4, 4, 4],
    "Strongly Agree": [3, 1, 0, 1, 1]
}

# Convert to DataFrame
df_likert = pd.DataFrame(likert_data)
df_likert.set_index("Item", inplace=True)

# Plot heatmap
plt.figure(figsize=(10, 6))
sns.heatmap(df_likert, annot=True, fmt="d", cmap="Blues")
plt.title("Heatmap of Likert Responses: Usability, Comfort, and Trust (Q4–Q8)")
plt.ylabel("Survey Item")
plt.xlabel("Response Category")
plt.tight_layout()
plt.show()
