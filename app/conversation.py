
from app.patient_profile import PatientProfile
from app.question_engine import QuestionEngine
from app.symptom_extractor import SymptomExtractor
from app.safety_screening import SafetyScreening


class Conversation:

    def __init__(self):
        self.profile = PatientProfile()
        self.question_engine = QuestionEngine()
        self.symptom_extractor = SymptomExtractor()
        self.safety = SafetyScreening()

    def start(self):
        return self.next_prompt()

    def next_prompt(self):

        question = self.question_engine.get_next_question(
            self.profile
        )

        if question["field"] is not None:
            question["type"] = "normal"
            return question

        safety_questions = self.safety.get_questions(
            self.profile
        )

        if safety_questions:
            question = safety_questions[0]
            return {
                "type": "safety",
                "field": question["id"],
                "question": question["question"]
            }

        return {"type": "complete", "field": None, "question": None}

    def process_response(self, field, answer, question_type="normal"):

        if question_type == "safety":
            self.safety.record_answer(
                self.profile, field, answer
            )

        else:
            self.question_engine.update_answer(
                self.profile, field, answer
            )

            if field == "associated_symptoms":
                symptoms = self.symptom_extractor.extract(answer)

                if symptoms:
                    self.profile.associated_symptoms = list(
                        dict.fromkeys(
                            self.profile.associated_symptoms + symptoms
                        )
                    )
                elif answer.lower() not in {"no", "na", "none", "n/a"}:
                    self.profile.associated_symptoms.append(answer.strip())

        return self.next_prompt()

    def get_profile(self):
        return self.profile.to_dict()
