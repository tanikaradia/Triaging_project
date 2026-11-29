
import re


SYMPTOM_ALIASES = {
    "fever": ["fever"],
    "cough": ["cough", "coughing"],
    "cold": ["cold", "common cold"],
    "sneezing": ["sneeze", "sneezes", "sneezing"],
    "nausea": ["nausea", "nausia", "nause"],
    "headache": ["headache", "headach", "head ache", "head pain"],
    "chest pain": ["chest pain", "pain in chest"],
    "breathlessness": ["breathlessness", "shortness of breath"],
    "vomiting": ["vomiting", "vomit"],
    "abdominal pain": ["abdominal pain", "stomach pain"],
    "body pain": ["body pain", "body ache"],
    "weakness": ["weakness"],
    "dizziness": ["dizziness", "dizzy"],
    "itching": ["itching"],
    "joint pain": ["joint pain"],
    "back pain": ["back pain"],
    "diarrhea": ["diarrhea", "loose motions"],
    "sore throat": ["sore throat"],
    "chills": ["chills", "shivering"],
    "exhaustion": ["exhaustion", "exhausted", "extreme tiredness", "exhaust"],
    "fatigue": ["fatigue", "tiredness"],
    "runny nose": ["runny nose", "nasal discharge"],
    "congestion": ["congestion", "blocked nose"],
    "body ache": ["body ache", "muscle pain"]
}


class SymptomExtractor:

    def extract(self, text):
        text = text.lower()
        found = []

        for symptom, aliases in SYMPTOM_ALIASES.items():
            for alias in aliases:
                pattern = r"\b" + re.escape(alias) + r"\b"

                if re.search(pattern, text):
                    found.append(symptom)
                    break

        return found
