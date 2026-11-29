
import pandas as pd
from pathlib import Path


DATA_PATH = Path("data/processed/final_triage_dataset.xlsx")


class DataLoader:

    def __init__(self):
        self.data = pd.read_excel(DATA_PATH)

    def get_summary(self):
        return {
            "total_records": len(self.data),
            "columns": list(self.data.columns)
        }

    def search_complaint(self, complaint):

        complaint = complaint.lower()

        matches = self.data[
            self.data["Primary_Complaint"]
            .astype(str)
            .str.lower()
            .str.contains(complaint, na=False)
        ]

        return matches.head(5)
