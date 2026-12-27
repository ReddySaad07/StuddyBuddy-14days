import streamlit as st
from langchain_core.messages import SystemMessage

from studybuddy.chat import chat, PERSONA
from studybuddy.chains import (
    explain_chain,
    study_chain,
    make_flashcards,
    make_quiz
)

st.set_page_config(
    page_title="StudyBuddy",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 StudyBuddy")
st.caption("Your AI-powered study companion")

# Sidebar navigation
mode = st.sidebar.radio(
    "Choose a mode",
    ["Chat", "Explain", "Flashcards", "Quiz"]
)

# ---------------- CHAT ----------------

if mode == "Chat":
    st.header("💬 Chat with StudyBuddy")

    if "history" not in st.session_state:
        st.session_state.history = [
            SystemMessage(content=PERSONA)
        ]

    if "messages" not in st.session_state:
        st.session_state.messages = []

    if st.sidebar.button("Clear chat"):
        st.session_state.history = [
            SystemMessage(content=PERSONA)
        ]
        st.session_state.messages = []
        st.rerun()

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_text = st.chat_input("Ask anything...")

    if user_text:
        st.session_state.messages.append({
            "role": "user",
            "content": user_text
        })

        with st.chat_message("user"):
            st.markdown(user_text)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                reply, history = chat(
                    st.session_state.history,
                    user_text
                )
                st.session_state.history = history
                st.markdown(reply)

        st.session_state.messages.append({
            "role": "assistant",
            "content": reply
        })

# ---------------- EXPLAIN ----------------

elif mode == "Explain":
    st.header("📖 Explain a topic")

    topic = st.text_input("Enter a topic")
    level = st.selectbox(
        "Choose your level",
        ["Beginner", "Intermediate", "Advanced"]
    )

    if st.button("Explain") and topic.strip():
        with st.spinner("Generating explanation..."):
            inputs = {"topic": topic, "level": level}

            explanation = explain_chain.invoke(inputs)
            revision = study_chain.invoke(inputs)

        st.subheader("Explanation")
        st.markdown(explanation)

        st.subheader("Revision points")
        st.markdown(revision)

# ---------------- FLASHCARDS ----------------

elif mode == "Flashcards":
    st.header("🗂️ Flashcards")

    topic = st.text_input("Enter a topic")

    if st.button("Generate flashcards") and topic.strip():
        with st.spinner("Creating flashcards..."):
            st.session_state.cards = make_flashcards(topic)

    if "cards" in st.session_state:
        cards = st.session_state.cards
        st.subheader(cards.topic)

        for i, card in enumerate(cards.cards, start=1):
            with st.expander(f"{i}. {card.question}"):
                st.write(card.answer)

# ---------------- QUIZ ----------------

elif mode == "Quiz":
    st.header("📝 Practice quiz")

    topic = st.text_input("Enter a topic")

    if st.button("Generate quiz") and topic.strip():
        with st.spinner("Creating quiz..."):
            st.session_state.quiz = make_quiz(topic)
            st.session_state.quiz_version = (
                st.session_state.get("quiz_version", 0) + 1
            )

    if "quiz" in st.session_state:
        quiz = st.session_state.quiz
        st.subheader(quiz.topic)

        answers = []

        for i, question in enumerate(quiz.questions):
            answer = st.radio(
                f"{i + 1}. {question.question}",
                question.options,
                index=None,
                key=f"quiz_{st.session_state.quiz_version}_{i}"
            )
            answers.append(answer)

        if st.button("Submit quiz"):
            if any(answer is None for answer in answers):
                st.warning("Answer all questions first.")
            else:
                score = 0

                for i, question in enumerate(quiz.questions):
                    correct = question.options[
                        question.correct_index
                    ]

                    if answers[i] == correct:
                        score += 1
                        st.success(f"Question {i + 1}: Correct!")
                    else:
                        st.error(
                            f"Question {i + 1}: "
                            f"Correct answer: {correct}"
                        )

                st.subheader(
                    f"Score: {score}/{len(quiz.questions)}"
                )