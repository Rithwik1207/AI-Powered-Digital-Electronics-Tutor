from groq import Groq

from dotenv import load_dotenv

from app.config.settings import (
    LLM_MODEL
)

import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def evaluate_answer(
    topic,
    question,
    student_answer
):

    prompt = f"""
            You are a Digital Electronics tutor reviewing a student's answer.

            Topic:
            {topic}

            Question:
            {question}

            Student Answer:
            {student_answer}

            Respond using exactly this format:

            Assessment:
            Briefly state whether the answer is correct, partially correct, or incorrect.

            Feedback:
            Explain what the student got right and what is missing.

            Better Answer:
            Provide a concise improved answer that would score well.

            Key Concept:
            State the most important concept the student should remember.

            Guidelines:
            - Be concise.
            - Be educational.
            - Do not assign scores.
            - Do not use examiner language.
            - Do not use phrases like:
            "An engineer would think..."
            "Conceptual correctness..."
            "Understanding level..."
            - Speak like a tutor giving feedback.
            """ 

    completion = client.chat.completions.create(

        model=LLM_MODEL,

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0.4
    )

    return (
        completion
        .choices[0]
        .message
        .content
    )
def generate_topic_summary(
    topic,
    lesson_content,
    quiz_feedback
):

    prompt = f"""
        You are an engineering tutor.

        Topic:
        {topic}

        Lesson Content:
        {lesson_content}

        Quiz Feedback:
        {quiz_feedback}

        Create a concise topic completion summary.

        Use exactly this structure:

        📌 What You Learned
        - ...

        📌 Areas Needing Reinforcement
        - ...

        📌 Prepare For Next Topic
        - ...

        Rules:
        - Keep under 150 words.
        - Be educational.
        - Be concise.
        - Focus on understanding.
        """

    completion = client.chat.completions.create(

        model=LLM_MODEL,

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0.3
    )

    return (
        completion
        .choices[0]
        .message
        .content
    )