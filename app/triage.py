from app.safety_screening import SafetyScreening

class Triage:

    DEPARTMENT_MAP = {
        "fever": "General Medicine",
        "cough": "General Medicine",
        "cold": "General Medicine",
        "sneezing": "General Medicine",
        "nausea": "General Medicine",
        "vomiting": "General Medicine",
        "headache": "General Medicine",
        "weakness": "General Medicine",
        "chest pain": "Emergency Department",
        "breathlessness": "Emergency Department",
        "abdominal pain": "General Medicine",
        "body pain": "General Medicine",
        "dizziness": "General Medicine",
        "joint pain": "Orthopedics",
        "back pain": "Orthopedics",
        "itching": "Dermatology",
        "sore throat": "General Medicine"
    }

    def assess(self, profile):

        symptoms = [
            (profile.get("primary_complaint") or "").lower()
        ]

        symptoms += [
            str(s).lower()
            for s in profile.get("associated_symptoms", [])
        ]

        departments = []

        for symptom in symptoms:
            for keyword, department in self.DEPARTMENT_MAP.items():
                if keyword in symptom and department not in departments:
                    departments.append(department)

        department = (
            departments[0]
            if len(departments) == 1
            else "Needs Manual Clinical Review"
        )

        red_flags = profile.get("red_flag_answers", {})
        emergency_reported = any(
            str(answer).strip().lower() in ["yes", "true"]
            for answer in red_flags.values()
        )
        if emergency_reported:
            department = "Emergency Department"

        safety = SafetyScreening()
        safety_status = safety.assess(
            type("Profile", (), {
                "red_flag_answers": red_flags
            })()
        )

        if safety_status == "EMERGENCY_ESCALATION":
            urgency = "Emergency escalation - immediate medical attention"
        elif safety_status == "SCREENING_INCOMPLETE":
            urgency = "Not assessed - safety screening incomplete"
        else:
            urgency = "No listed red flags reported - clinician review required"

        return {
            "suggested_department": department,
            "urgency": urgency,
            "safety_status": safety_status,
            "clinical_review_required": True
        }
