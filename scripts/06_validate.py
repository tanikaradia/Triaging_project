
import pandas as pd

file = "data/processed/final_triage_dataset.xlsx"
df = pd.read_excel(file)

print("Total records:", len(df))
print("Total columns:", len(df.columns))

print("\nMissing values:")
print(df.isnull().sum())

print("\nPrimary complaint distribution:")
print(df["Primary_Complaint"].value_counts().head(20))

print("\nDuration distribution:")
print(df["Duration"].value_counts().head(15))

print("\nRed flag distribution:")
print(df["Red_Flag"].value_counts())

print("\nUnreviewed primary complaints:")
print(
    (df["Primary_Complaint"] == "Needs manual review").sum()
)

print("\nValidation completed!")
