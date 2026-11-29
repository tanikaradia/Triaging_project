
from app.conversation import Conversation
from app.triage import Triage


def main():

    conversation = Conversation()
    triage = Triage()

    print("\n--- Healthcare Triage Assistant ---\n")

    question = conversation.start()

    while question["field"] is not None:

        print("\nAssistant:", question["question"])
        answer = input("Patient: ").strip()

        if question["type"] == "safety":
            if answer.lower() not in ["yes", "no"]:
                print("Please answer yes or no.")
                continue

        elif not conversation.question_engine.validate_answer(
            question["field"], answer
        ):
            print("Please provide a valid answer.")
            continue

        question = conversation.process_response(
            question["field"],
            answer,
            question["type"]
        )

    profile = conversation.get_profile()

    print("\n--- Patient Profile ---")
    for key, value in profile.items():
        print(f"{key}: {value}")

    print("\n--- Triage Assessment ---")
    result = triage.assess(profile)

    for key, value in result.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
