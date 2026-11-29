
import pandas as pd

df = pd.read_excel(
    "data/processed/structured_complaints.xlsx"
)

final_columns = [
    "Primary_Complaint",
    "Duration",
    "Associated_Symptoms",
    "Red_Flag",
    "Suggested_Pre_Consult",
    "Additional_Remarks"
]

final_df = df[final_columns].copy()

final_df.to_excel(
    "data/processed/final_triage_dataset.xlsx",
    index=False
)

print("Final dataset created!")
print("Shape:", final_df.shape)
print(final_df.head(10).to_string(index=False))
