
import streamlit as st
from app.conversation import Conversation
from app.triage import Triage

st.set_page_config(
    page_title="Healthcare Triage Assistant",
    page_icon="🏥"
)

st.title("Healthcare Triage Assistant")
st.caption("Conversational patient information collection")

if "conversation" not in st.session_state:
    st.session_state.conversation = Conversation()
    st.session_state.question = st.session_state.conversation.start()
    st.session_state.messages = []
    st.session_state.result = None

conversation = st.session_state.conversation

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.session_state.question

if question["field"] is not None:
    answer = st.chat_input("Type your answer...")

    if answer:
        if question["type"] == "safety":
            valid = answer.strip().lower() in ["yes", "no"]
        else:
            valid = conversation.question_engine.validate_answer(
                question["field"], answer
            )

        if not valid:
            st.warning("Please provide details, or type No if none.")
        else:
            st.session_state.messages.append(
                {"role": "user", "content": answer}
            )

            try:
                next_question = conversation.process_response(
                    question["field"], answer, question["type"]
                )

                st.session_state.question = next_question

                if next_question["field"] is not None:
                    st.session_state.messages.append(
                        {
                            "role": "assistant",
                            "content": next_question["question"]
                        }
                    )
                else:
                    st.session_state.result = Triage().assess(
                        conversation.get_profile()
                    )

                st.rerun()

            except ValueError as error:
                st.error(str(error))

if not st.session_state.messages and question["field"] is not None:
    st.session_state.messages.append(
        {"role": "assistant", "content": question["question"]}
    )
    st.rerun()

if st.session_state.result is not None:
    st.divider()

    st.subheader("Patient Profile")
    st.json(conversation.get_profile())

    st.subheader("Triage Assessment")
    result = st.session_state.result

    st.write("**Suggested Department:**", result["suggested_department"])
    st.write("**Urgency:**", result["urgency"])
    st.write("**Safety Status:**", result["safety_status"])

    st.warning(
        "Preliminary decision-support prototype. "
        "Clinical review is required."
    )

    if st.button("Start New Conversation"):
        for key in ["conversation", "question", "messages", "result"]:
            del st.session_state[key]
        st.rerun()
