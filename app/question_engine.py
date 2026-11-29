import re
from difflib import SequenceMatcher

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

    LIST_FIELDS = {
        "associated_symptoms",
        "medical_history",
        "medications",
        "allergies"
    }

    def normalize(self, answer):
        answer = answer.strip().lower()
        answer = re.sub(r"[.!?,]+$", "", answer)
        return answer.strip()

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
            raise ValueError("Invalid question field.")

        answer = answer.strip()
        normalized = self.normalize(answer)

        if not self.validate_answer(field, answer):
            raise ValueError("Invalid answer.")

        # If patient says yes, ask for specific details.
        if field in self.LIST_FIELDS:
            if normalized in self.POSITIVE_ANSWERS:
                return False

            if normalized in self.NEGATIVE_ANSWERS:
                value = []
            else:
                value = [answer]

        else:
            value = answer

        profile.update(field, value)

        if field not in profile.answered_fields:
            profile.answered_fields.append(field)

        return True

    def validate_answer(self, field, answer):

        answer = answer.strip()
        normalized = self.normalize(answer)

        if field not in self.QUESTIONS:
            return False

        if len(answer) < 2:
            return False

        if not any(char.isalpha() for char in answer):
            return False

        # Reject likely misspellings of yes/no.
        first_word = normalized.split()[0]

        for valid_word in self.POSITIVE_ANSWERS | self.NEGATIVE_ANSWERS:
            similarity = SequenceMatcher(
                None, first_word, valid_word
            ).ratio()

            if (
                first_word != valid_word
                and similarity >= 0.80
            ):
                return False

        # Duration validation.
        if field == "duration":

            duration_pattern = (
                r"\b\d+\s*"
                r"(day|days|week|weeks|month|months|year|years|"
                r"hour|hours|minute|minutes)\b"
            )

            if re.search(duration_pattern, normalized):
                return True

            natural_duration = {
                "today",
                "yesterday",
                "since morning",
                "since yesterday",
                "since last night",
                "since childhood"
            }

            return normalized in natural_duration

        return True
