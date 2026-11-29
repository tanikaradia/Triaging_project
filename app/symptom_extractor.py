
import re


SYMPTOMS = [
    "fever", "cough", "headache", "chest pain",
    "breathlessness", "vomiting", "nausea",
    "abdominal pain", "stomach pain", "body pain",
    "weakness", "dizziness", "itching",
    "joint pain", "back pain", "diarrhea",
    "cold", "sore throat"
]


class SymptomExtractor:

    def extract(self, text):
        text = text.lower()
        found = []

        for symptom in SYMPTOMS:
            pattern = r"\b" + re.escape(symptom) + r"\b"

            if re.search(pattern, text):
                found.append(symptom)

        return list(dict.fromkeys(found))
