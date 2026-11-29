
class QuestionEngine:

    QUESTIONS = {
        "primary_complaint": "What is the main health problem you are experiencing?",
        "duration": "How long have you been experiencing this problem?",
        "associated_symptoms": "Are you experiencing any other symptoms along with this?",
        "medical_history": "Do you have any existing medical conditions or relevant medical history?",
        "medications": "Are you currently taking any medications?",
        "allergies": "Do you have any known medication or other allergies?"
    }

    NEGATIVE_ANSWERS = {
        "no", "nope", "nooo", "noooo",
        "none", "nothing", "na", "n/a",
        "not applicable"
    }

    POSITIVE_ANSWERS = {
        "yes", "yeah", "yep", "yea"
    }

    def get_next_question(self, profile):

        for field, question in self.QUESTIONS.items():
            if field not in profile.answered_fields:
                return {"field": field, "question": question}

        return {"field": None, "question": None}

    def update_answer(self, profile, field, answer):

        if field not in self.QUESTIONS:
            raise ValueError("Invalid question field.")

        answer = answer.strip()

        if not self.validate_answer(field, answer):
            raise ValueError("Invalid answer.")

        if field in [
            "associated_symptoms",
            "medical_history",
            "medications",
            "allergies"
        ]:

            if answer.lower() in self.NEGATIVE_ANSWERS:
                value = []

            elif answer.lower() in self.POSITIVE_ANSWERS:
                value = ["Yes - details not specified"]

            else:
                value = [answer]

        else:
            value = answer

        profile.update(field, value)

        if field not in profile.answered_fields:
            profile.answered_fields.append(field)

    def validate_answer(self, field, answer):

        answer = answer.strip()

        if len(answer) < 2:
            return False

        if not any(char.isalpha() for char in answer):
            return False

        if field == "duration":
            import re

            return bool(
                re.search(
                    r"\d+\s*(day|days|week|weeks|month|months|year|years)",
                    answer.lower()
                )
                or any(
                    word in answer.lower()
                    for word in ["yesterday", "today", "since morning"]
                )
            )

        return True
