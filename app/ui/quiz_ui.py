"""
=========================================================
QUIZ UI MODULE
=========================================================

Purpose:
--------
Handles quiz rendering, answer collection,
evaluation triggering, and feedback display.

Responsibilities:
-----------------
- Render quiz questions
- Collect student responses
- Trigger quiz evaluation
- Display educational feedback

This module does NOT:
--------------------
- generate quiz questions
- evaluate answers
- manage course progression

Those responsibilities belong to:
- quiz_generator.py
- quiz_evaluator.py
- course_manager.py

Project Role:
-------------
Educational Assessment Layer

=========================================================
"""
import streamlit as st
from app.quizzes.quiz_generator import (
    generate_quiz
)

from app.quizzes.quiz_evaluator import (
    evaluate_answer,
    generate_topic_summary
)

def initialize_quiz(current_course_topic):

    if not st.session_state.quiz_questions:

        quiz = generate_quiz(
            current_course_topic,
            st.session_state.last_lesson_content
    )

        st.session_state.quiz_questions = quiz

        st.session_state.quiz_answers = {}

        st.session_state.quiz_feedback = []

        st.session_state.quiz_submitted = False

def render_quiz_ui(current_course_topic):
    # =========================
    # Persistent Quiz UI
    # =========================

    if st.session_state.quiz_questions:

        st.divider()

        st.subheader("🧠 Quick Knowledge Check")

        for i, question in enumerate(
            st.session_state.quiz_questions
        ):

            st.markdown(question)

            answer = st.text_area(

                f"✍ Your Answer {i+1}",

                value=st.session_state.quiz_answers.get(i, ""),

                key=f"quiz_box_{i}"
            )

            st.session_state.quiz_answers[i] = answer


        if st.button(
            "✅ Evaluate My Understanding",
            key="evaluate_quiz"
        ):

            feedback_results = []

            for i, question in enumerate(
                st.session_state.quiz_questions
            ):

                student_answer = (
                    st.session_state.quiz_answers.get(i, "")
                )

                feedback = evaluate_answer(

                    current_course_topic,

                    question,

                    student_answer
                )

                feedback_results.append(feedback)

            st.session_state.quiz_feedback = (
                    feedback_results
    )

            summary = generate_topic_summary(

                current_course_topic,

                st.session_state.last_lesson_content,

                "\n\n".join(feedback_results)
        )

            st.session_state.topic_summary = summary

            st.session_state.quiz_submitted = True

            st.rerun()


        if st.session_state.quiz_submitted:

            st.divider()

            st.subheader("📘 Evaluation Feedback")

            for i, feedback in enumerate(
                st.session_state.quiz_feedback
            ):

                st.markdown(
                    f"### Feedback for Question {i+1}"
                )

                st.markdown(feedback)

                st.divider()
            
            st.divider()

            st.subheader("📌 Topic Summary")

            st.info(
                st.session_state.topic_summary
    )