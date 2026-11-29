
class QuestionEngine:

    QUESTIONS = {
        "primary_complaint":
            "What is your main health problem?",

        "duration":
            "How long have you been experiencing it?",

        "associated_symptoms":
            "Any other symptoms? If yes, mention them.",

        "medical_history":
            "Any existing medical conditions? If yes, mention them.",

        "medications":
            "Taking any medications? If yes, list them.",

        "allergies":
            "Any known allergies? If yes, specify them."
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

        list_fields = [
            "associated_symptoms",
            "medical_history",
            "medications",
            "allergies"
        ]

        if field in list_fields and answer.lower() in self.POSITIVE_ANSWERS:
            return False

        if field in list_fields:
            value = (
                []
                if answer.lower() in self.NEGATIVE_ANSWERS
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
                    r"\d+\s*(day|days|week|weeks|month|months|year|years)",
                    answer.lower()
                )
                or any(
                    word in answer.lower()
                    for word in ["yesterday", "today", "since morning"]
                )
            )

        return True
