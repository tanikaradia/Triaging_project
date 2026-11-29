
class QuestionEngine:

    QUESTIONS = {
        "primary_complaint": "What is the main health problem you are experiencing?",
        "duration": "How long have you been experiencing this problem?",
        "associated_symptoms": "Are you experiencing any other symptoms along with this?",
        "medical_history": "Do you have any existing medical conditions or relevant medical history?",
        "medications": "Are you currently taking any medications?",
        "allergies": "Do you have any known medication or other allergies?"
    }

    def get_next_question(self, profile):

        for field, question in self.QUESTIONS.items():

            value = getattr(profile, field)

            if not value:
                return {
                    "field": field,
                    "question": question
                }

        return {
            "field": None,
            "question": None
        }

    def update_answer(self, profile, field, answer):

        if field not in self.QUESTIONS:
            raise ValueError(f"Invalid question field: {field}")

        if not answer or not answer.strip():
            raise ValueError("Answer cannot be empty.")

        if field in ["associated_symptoms", "medical_history",
                     "medications", "allergies"]:
            profile.update(field, [answer.strip()])
        else:
            profile.update(field, answer.strip())
