
import pandas as pd
import re

INPUT = "data/processed/cleaned_appointments.xlsx"
OUTPUT = "data/processed/duration_extracted.xlsx"

df = pd.read_excel(INPUT)

duration_pattern = re.compile(
    r"(\d+(?:\s*[-–]\s*\d+)?)\s*"
    r"(years?|yrs?|yr|y|months?|mos?|weeks?|wks?|wk|days?|dayes?|d)\b",
    re.IGNORECASE
)

def extract_durations(value):
    if pd.isna(value) or not str(value).strip():
        return "Not documented"

    # Use original complaint, not cleaned text
    segments = re.split(r"[,;\n]", str(value))
    results = []

    for segment in segments:
        segment = segment.strip()
        matches = list(duration_pattern.finditer(segment))

        for match in matches:
            number = re.sub(r"\s+", "", match.group(1))
            unit = match.group(2).lower()

            if unit in ["year", "years", "yr", "yrs", "y"]:
                unit = "year"
            elif unit in ["month", "months", "mos"]:
                unit = "month"
            elif unit in ["week", "weeks", "wk", "wks"]:
                unit = "week"
            else:
                unit = "day"

            plural = number != "1"
            duration = f"{number} {unit}{'s' if plural else ''}"

            complaint = segment[:match.start()]
            complaint = re.sub(r"[*\s:,-]+$", "", complaint)
            complaint = re.sub(r"\b(in|for|of)\s*$", "", complaint.strip())

            if complaint:
                results.append(f"{complaint.strip()}: {duration}")
            else:
                results.append(duration)

    # Remove duplicate entries while preserving order
    results = list(dict.fromkeys(results))

    return "; ".join(results) if results else "Not documented"


df["Duration"] = df["Chief_Complaints"].apply(extract_durations)

df.to_excel(OUTPUT, index=False)

print("Duration extraction completed!")
print(
    df[["Chief_Complaints", "Duration"]]
    .head(25)
    .to_string(index=False)
)
print("Records:", len(df))
print(
    "Durations documented:",
    (df["Duration"] != "Not documented").sum()
)
