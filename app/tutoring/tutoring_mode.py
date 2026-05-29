"""
tutoring_mode.py

Purpose:
Determines tutoring behavior mode based on
student query characteristics.

This helps the tutor adapt explanation style
instead of using one fixed teaching approach.
"""

def detect_tutoring_mode(user_query):

    """
    Detects tutoring mode from user query.
    """

    query = user_query.lower()

    clarification_keywords = [

        "still don't understand",

        "still dont understand",

        "confused",

        "simplify",

        "explain again",

        "didn't understand",

        "dont understand"
    ]

    technical_keywords = [

        "mathematically",

        "derive",

        "equation",

        "timing analysis",

        "implementation",

        "circuit level",

        "transistor level"
    ]

    # Clarification mode
    if any(

        keyword in query

        for keyword in clarification_keywords
    ):

        return "clarification"

    # Technical deep-dive mode
    if any(

        keyword in query

        for keyword in technical_keywords
    ):

        return "technical"

    # Default beginner-friendly mode
    return "beginner"