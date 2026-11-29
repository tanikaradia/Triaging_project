
import pandas as pd
import re

# Read the output of script 03
df = pd.read_excel(
    "data/processed/duration_extracted.xlsx"
)

# Common complaint terms and their standardized names
symptom_map = {
    "shortness of breath": "Breathlessness",
    "breathlessness": "Breathlessness",
    "breathless": "Breathlessness",
    "breathe": "Breathing difficulty",
    "pain in chest": "Chest pain",
    "chest pain": "Chest pain",
    "general body ache": "General body pain",
    "general body pain": "General body pain",
    "body ache": "Body ache",
    "loss of appetite": "Loss of appetite",
    "weakness": "Weakness",
    "wekness": "Weakness",
    "generalised weakness": "Generalized weakness",
    "genrulised wekness": "Generalized weakness",
    "backache": "Backache",
    "back pain": "Back pain",
    "joint pain": "Joint pain",
    "pv discharge": "Vaginal discharge",
    "bloody discharge": "Bloody discharge",
    "irregular menses": "Irregular menstruation",
    "irregular menstrual": "Irregular menstruation",
    "amenorrhea": "Amenorrhea",
    "hypomennorhea": "Hypomenorrhea",
    "infertility": "Infertility",
    "hyperprolactin": "Hyperprolactinemia",
    "cough": "Cough",
    "fever": "Fever",
    "cold": "Cold symptoms",
    "allergy": "Allergy",
    "alergy": "Allergy",
    "breast pain": "Breast pain",
    "lower abdomen": "Lower abdominal pain",
    "abdominal pain": "Abdominal pain",
    "hypertension": "Hypertension",
    "hypertention": "Hypertension",
    "sneezing": "Sneezing",
    "snezing": "Sneezing",
    "itching": "Itching",
    "perineal area": "Perineal itching",
    "breast": "Breast complaint",
    "breast pain": "Breast pain",
    "trying for conception": "Difficulty conceiving",
    "bachache": "Backache",
    "menstrual": "Menstrual irregularity",
}
symptom_map.update({
    "pain in knee": "Knee pain",
    "pain in b/l knee": "Bilateral knee pain",
    "pain in b/l kneee": "Bilateral knee pain",
    "pain abdomen": "Abdominal pain",
    "pain in abdomen": "Abdominal pain",
    "abdomen pain": "Abdominal pain",
    "body pain": "Body pain",
    "pain in back": "Back pain",
    "low backche": "Lower back pain",
    "generalised weekness": "Generalized weakness",
    "weekness": "Weakness",
    "headach": "Headache",
    "pin in chest": "Chest pain",
    "teath": "Teeth complaint",
    "oral ulcer": "Oral ulcer",
    "non healing wound": "Non-healing wound",
    "hypothyroidism": "Hypothyroidism",
    "hypothyloidism": "Hypothyroidism",
    "sugar high": "High blood sugar",
    "t2dm": "Type 2 diabetes",
    "uti": "Urinary tract infection",
    "aub": "Abnormal uterine bleeding",
    "biochemical pregnancy": "Biochemical pregnancy",
})

# Match longer phrases first
terms = sorted(symptom_map, key=len, reverse=True)


def extract_symptoms(value):
    if pd.isna(value) or not str(value).strip():
        return pd.Series(["Not documented", "Not documented"])

    text = str(value).lower()
    matches = []

    for term, standardized in symptom_map.items():
        pattern = r"(?<!\w)" + re.escape(term) + r"(?!\w)"

        for match in re.finditer(pattern, text):
            matches.append((
                match.start(),
                -len(term),
                match.end(),
                standardized
            ))

    # First-mentioned symptom comes first
    matches.sort(key=lambda x: (x[0], x[1]))

    found = []
    occupied_until = -1

    for start, neg_length, end, standardized in matches:
        if start < occupied_until:
            continue

        if standardized not in found:
            found.append(standardized)

        occupied_until = end

    if not found:
        return pd.Series([
            "Needs manual review",
            "Needs manual review"
        ])

    return pd.Series([
        found[0],
        ", ".join(found[1:]) if len(found) > 1 else "None documented"
    ])


df[["Primary_Complaint", "Associated_Symptoms"]] = (
    df["Chief_Complaints"].apply(extract_symptoms)
)

df["Red_Flag"] = "Unknown"
df["Suggested_Pre_Consult"] = "Requires clinical review"
df["Additional_Remarks"] = "Review extracted fields"
df["Missing_Information"] = "Requires follow-up assessment"

df.to_excel(
    "data/processed/structured_complaints.xlsx",
    index=False
)

print("Extraction completed!")
print(
    df[[
        "Chief_Complaints",
        "Primary_Complaint",
        "Associated_Symptoms",
        "Duration"
    ]].head(25).to_string(index=False)
)
