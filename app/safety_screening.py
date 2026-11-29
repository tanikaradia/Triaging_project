
class SafetyScreening:

    
    QUESTIONS = [
        {
            "id": "breathing_chest",
            "question": "Are you experiencing severe breathing difficulty or severe/persistent chest pain?"
        },
        {
            "id": "neurological",
            "question": "Have you experienced fainting, sudden confusion, one-sided weakness, or difficulty speaking?"
        },
        {
            "id": "other_emergency",
            "question": "Are you experiencing severe uncontrolled bleeding or sudden face/tongue swelling?"
        }
    ]


    def get_questions(self, profile):

        if "yes" in profile.red_flag_answers.values():
            return []

        return [
            q for q in self.QUESTIONS
            if q["id"] not in profile.red_flag_answers
        ]

    def record_answer(self, profile, question_id, answer):

        if question_id not in [q["id"] for q in self.QUESTIONS]:
            raise ValueError("Invalid safety question.")

        answer = answer.strip().lower()

        if answer not in ["yes", "no"]:
            raise ValueError("Please answer yes or no.")

        profile.red_flag_answers[question_id] = answer

    def assess(self, profile):

        if any(
            answer == "yes"
            for answer in profile.red_flag_answers.values()
        ):
            return "EMERGENCY_ESCALATION"

        if len(profile.red_flag_answers) < len(self.QUESTIONS):
            return "SCREENING_INCOMPLETE"

        return "NO_LISTED_RED_FLAGS_REPORTED"
