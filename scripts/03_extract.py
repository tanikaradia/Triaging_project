import pandas as pd
import re

df = pd.read_excel(
    "data/processed/cleaned_appointments.xlsx"
)

def extract_duration(text):
    pattern = (
        r"(\d+)\s*"
        r"(days?|d|weeks?|w|months?|m|years?|y)"
    )

    match = re.search(pattern, str(text))

    if match:
        return f"{match.group(1)} {match.group(2)}"

    return "Not documented"

df["Duration"] = df["Clean_Complaint"].apply(
    extract_duration
)

df.to_excel(
    "data/processed/duration_extracted.xlsx",
    index=False
)

print("Duration extraction completed!")