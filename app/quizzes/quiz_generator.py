from groq import Groq

from app.config.settings import (
    LLM_MODEL
)

from dotenv import load_dotenv

import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_quiz(
    topic,
    lesson_content
    ):

    prompt = f"""
        You are creating a quiz for a student.

        Topic:
        {topic}

        Lesson Content:
        {lesson_content}

        Generate 3 conceptual questions.

        Rules:

        - Only ask about concepts explicitly taught in the lesson.
        - Do not ask about topics that were not covered.
        - Test understanding rather than memorization.
        - Start easy and gradually increase difficulty.
        - Keep questions short.
        - Return only the questions.
        """

    completion = client.chat.completions.create(

        model=LLM_MODEL,

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0.5
    )

    quiz_text = (
    completion
    .choices[0]
    .message
    .content
    )

    questions = [

    q.strip()

    for q in quiz_text.split("\n")

    if q.strip()
    ]

    return questions