
from app.patient_profile import PatientProfile
from app.question_engine import QuestionEngine
from app.symptom_extractor import SymptomExtractor


class Conversation:

    def __init__(self):
        self.profile = PatientProfile()
        self.question_engine = QuestionEngine()
        self.symptom_extractor = SymptomExtractor()

    def start(self):
        return self.question_engine.get_next_question(self.profile)

    def process_response(self, field, answer):

        self.question_engine.update_answer(
            self.profile, field, answer
        )

        if field == "associated_symptoms":
            symptoms = self.symptom_extractor.extract(answer)

            self.profile.associated_symptoms = list(
                dict.fromkeys(
                    self.profile.associated_symptoms + symptoms
                )
            )

        return self.question_engine.get_next_question(
            self.profile
        )

    def get_profile(self):
        return self.profile.to_dict()
