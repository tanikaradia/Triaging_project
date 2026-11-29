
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

            if field not in profile.answered_fields:
                return {
                    "field": field,
                    "question": question
                }

        return {"field": None, "question": None}

    def update_answer(self, profile, field, answer):

        if field not in self.QUESTIONS:
            raise ValueError(f"Invalid question field: {field}")

        if not answer or not answer.strip():
            raise ValueError("Answer cannot be empty.")

        answer = answer.strip()

        negative_answers = {
            "no", "nope", "none", "nothing",
            "na", "n/a", "not applicable"
        }

        if field in [
            "associated_symptoms",
            "medical_history",
            "medications",
            "allergies"
        ]:
            value = (
                []
                if answer.lower() in negative_answers
                else [answer]
            )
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
                    r"\d+\s*(day|days|week|weeks|month|months|year|years|hour|hours)",
                    answer.lower()
                )
                or any(
                    word in answer.lower()
                    for word in ["yesterday", "today", "since morning"]
                )
            )

        if answer.lower() in {"r", "f", "ok", "hmm", "idk"}:
            return False

        return True
