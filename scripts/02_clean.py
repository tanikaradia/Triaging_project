import pandas as pd
import re

df = pd.read_excel("data/raw/appointments.xlsx")

def clean_text(text):
    if pd.isna(text):
        return ""

    text = str(text).lower().strip()
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"[^\w\s]", "", text)

    return text

df["Clean_Complaint"] = df["Chief_Complaints"].apply(clean_text)

df.to_excel(
    "data/processed/cleaned_appointments.xlsx",
    index=False
)

print("Cleaning completed!")