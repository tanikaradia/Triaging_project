
import pandas as pd

df = pd.read_excel(
    "data/processed/structured_complaints.xlsx"
)

# Keep records where complaint exists but extraction failed
unmatched = df[
    (df["Primary_Complaint"] == "Needs manual review") &
    (df["Chief_Complaints"].notna())
].copy()

# Count repeated complaints
report = (
    unmatched.groupby("Chief_Complaints")
    .size()
    .reset_index(name="Frequency")
    .sort_values("Frequency", ascending=False)
)

report.to_excel(
    "data/processed/unmatched_complaints.xlsx",
    index=False
)

print("Unmatched records:", len(unmatched))
print("Unique complaints:", len(report))
print("\nTop 30 unmatched complaints:")
print(report.head(30).to_string(index=False))
