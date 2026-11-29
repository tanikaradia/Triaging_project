import json
import streamlit as st
from app.conversation import Conversation
from app.triage import Triage
import hashlib
import io
import speech_recognition as sr
from gtts import gTTS

st.set_page_config(
    page_title="Healthcare Triage Assistant",
    page_icon="🏥",
    layout="centered"
)

st.title("Healthcare Triage Assistant")
st.caption("Conversational patient information collection")

if "conversation" not in st.session_state:
    st.session_state.conversation = Conversation()
    st.session_state.question = st.session_state.conversation.start()
    st.session_state.messages = []
    st.session_state.result = None
    st.session_state.last_audio_hash = None

if "tts_question" not in st.session_state:
    st.session_state.tts_question = None

if "tts_audio" not in st.session_state:
    st.session_state.tts_audio = None

conversation = st.session_state.conversation

# Display conversation history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.session_state.question

# Collect patient responses
if st.session_state.result is None and question["field"] is not None:
    # Generate speech only when the question changes
    if st.session_state.tts_question != question["question"]:

        try:
            tts = gTTS(
                text=question["question"],
                lang="en"
            )

            audio_buffer = io.BytesIO()
            tts.write_to_fp(audio_buffer)

            st.session_state.tts_audio = audio_buffer.getvalue()
            st.session_state.tts_question = question["question"]

        except Exception as error:
            st.warning(f"Speech generation unavailable: {error}")
            st.session_state.tts_audio = None

    # Display generated speech
    if st.session_state.tts_audio:
        if st.session_state.tts_audio:
            # st.success("TTS audio generated successfully.")

            # st.write("Audio size:", len(st.session_state.tts_audio), "bytes")

            st.audio(
                st.session_state.tts_audio,
                format="audio/mpeg"
            )
    else:
        st.warning("No TTS audio was generated.")
    text_answer = st.chat_input("Type your answer...")
    audio_file = st.audio_input(
        "Or record your answer",
        key=f"audio_{question['field']}"
    )

    answer = text_answer

    # Convert voice to text
    if not answer and audio_file is not None:

        audio_bytes = audio_file.getvalue()
        audio_hash = hashlib.sha256(audio_bytes).hexdigest()

        if audio_hash != st.session_state.last_audio_hash:

            recognizer = sr.Recognizer()

            try:
                with sr.AudioFile(io.BytesIO(audio_bytes)) as source:
                    audio = recognizer.record(source)

                answer = recognizer.recognize_google(audio)

                st.session_state.last_audio_hash = audio_hash

            except sr.UnknownValueError:
                st.warning("Sorry, I could not understand the audio. Please try again.")

            except sr.RequestError:
                st.error("Speech recognition service is unavailable. Check your internet connection.")

            except Exception as error:
                st.error(f"Audio processing error: {error}")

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
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": next_question["question"]
                    })
                else:
                    st.session_state.result = Triage().assess(
                        conversation.get_profile()
                    )

                st.rerun()

            except ValueError as error:
                st.error(str(error))

# Display initial question
if (
    st.session_state.result is None
    and not st.session_state.messages
    and question["field"] is not None
):
    st.session_state.messages.append({
        "role": "assistant",
        "content": question["question"]
    })
    st.rerun()

# Display final results
if st.session_state.result is not None:
    st.divider()

    profile = conversation.get_profile()
    result = st.session_state.result

    st.subheader("Patient Profile")

    st.markdown("**Primary Complaint**")
    st.write(profile.get("primary_complaint") or "Not provided")

    st.markdown("**Duration**")
    st.write(profile.get("duration") or "Not provided")

    st.markdown("**Associated Symptoms**")
    st.write(", ".join(profile.get("associated_symptoms", [])) or "None reported")

    st.markdown("**Medical History**")
    st.write(", ".join(profile.get("medical_history", [])) or "None reported")

    st.markdown("**Medications**")
    st.write(", ".join(profile.get("medications", [])) or "None reported")

    st.markdown("**Allergies**")
    st.write(", ".join(profile.get("allergies", [])) or "None reported")

    with st.expander("Additional Patient Information"):

        st.markdown("**Vitals**")
        st.write(profile.get("vitals") or "Not recorded")

        st.markdown("**Red Flag Responses**")
        for key, value in profile.get("red_flag_answers", {}).items():
            st.write(f"- {key.replace('_', ' ').title()}: {value}")

        st.markdown("**Missing Information**")
        st.write(", ".join(profile.get("missing_information", [])) or "None")

        st.markdown("**Completed Questions**")
        st.write(", ".join(profile.get("answered_fields", [])) or "None")

    st.divider()

    st.subheader("Triage Assessment")

    st.markdown(f"**Suggested Department:** {result['suggested_department']}")
    st.markdown(f"**Urgency:** {result['urgency']}")
    st.markdown(f"**Safety Status:** {result['safety_status']}")

    st.warning(
        "Preliminary decision-support prototype. "
        "Clinical review is required."
    )

    if st.button("Start New Conversation"):
        for key in ["conversation", "question", "messages", "result"]:
            del st.session_state[key]
        st.rerun()
