
class Triage:

    DEPARTMENT_MAP = {
        "fever": "General Medicine",
        "cough": "General Medicine",
        "cold": "General Medicine",
        "headache": "General Medicine",
        "weakness": "General Medicine",
        "chest pain": "Emergency Department",
        "breathlessness": "Emergency Department",
        "abdominal pain": "General Medicine",
        "stomach pain": "General Medicine",
        "joint pain": "Orthopedics",
        "back pain": "Orthopedics",
        "itching": "Dermatology"
    }

    def assess(self, profile):

        complaint = (profile.get("primary_complaint") or "").lower()

        department = "Needs Manual Clinical Review"

        for symptom, dept in self.DEPARTMENT_MAP.items():
            if symptom in complaint:
                department = dept
                break

        red_flags = profile.get("red_flag_answers", {})
        emergency_reported = any(
            str(answer).strip().lower() in ["yes", "true"]
            for answer in red_flags.values()
        )

        if emergency_reported:
            urgency = "Emergency escalation - immediate medical attention"
        else:
            urgency = "Not assessed - clinician review required"

        return {
            "suggested_department": department,
            "urgency": urgency,
            "clinical_review_required": True
        }
