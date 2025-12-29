import pandas as pd

# Step 1: Load the Excel file
file_path = 'LaughsenseResponse.xlsx'  # Update path if needed
df = pd.read_excel(file_path)

# Step 2: Clean up
df = df.dropna(how='all')
df.columns = df.columns.str.strip()

# Step 3: Extract timestamp and Likert response columns
timestamp_col = df.columns[0]  # Assuming the first column is timestamp
likert_columns = df.columns[1:11]  # Assuming next 10 are Likert questions

# Step 4: Create full Likert DataFrame with timestamp
df_likert = df[[timestamp_col] + list(likert_columns)]

# Step 5: Map Likert responses to numerical scale
likert_scale = {
    'Strongly Disagree': 1,
    'Disagree': 2,
    'Neutral': 3,  # If used
    'Agree': 4,
    'Strongly Agree': 5
}
df_numeric = df_likert.copy()
df_numeric[likert_columns] = df_numeric[likert_columns].replace(likert_scale)

# Step 6: Export cleaned numeric Likert data (with timestamp)
df_numeric.to_csv('cleaned_likert_data_with_timestamp.csv', index=False)

# Step 7: Compute summary statistics
summary = df_numeric[likert_columns].agg(['mean', 'std']).transpose()

# Step 8: Compute percentage agreement (Agree or Strongly Agree)
agree_percent = df_likert[likert_columns].apply(lambda x: ((x == 'Agree') | (x == 'Strongly Agree')).mean() * 100)
summary['Agree %'] = agree_percent.round(2)

# Step 9: Reset index and add descriptions
summary = summary.reset_index().rename(columns={'index': 'Item', 'mean': 'Mean', 'std': 'Std Dev'})

descriptions = {
    likert_columns[0]: 'Laughter-based mood app supports well-being',
    likert_columns[1]: 'Laughter/facial analysis is valuable',
    likert_columns[2]: 'Would use app regularly',
    likert_columns[3]: 'Comfortable recording face in secure app',
    likert_columns[4]: 'Trust app to protect data',
    likert_columns[5]: 'Core features are easy to use',
    likert_columns[6]: 'Mood results seem reliable',
    likert_columns[7]: 'Suitable for all tech experience levels',
    likert_columns[8]: 'Humour makes app engaging',
    likert_columns[9]: 'Would recommend app to others'
}
summary['Description (Paraphrased)'] = summary['Item'].map(descriptions)

# Step 10: Rearrange and export summary
final_table = summary[['Item', 'Description (Paraphrased)', 'Mean', 'Std Dev', 'Agree %']]
final_table.to_csv('likert_summary_statistics.csv', index=False)

print("✅ Exported:\n- cleaned_likert_data_with_timestamp.csv\n- likert_summary_statistics.csv")
