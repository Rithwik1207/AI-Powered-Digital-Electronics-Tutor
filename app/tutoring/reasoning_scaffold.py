"""
reasoning_scaffold.py

Purpose:
Builds structured reasoning scaffolds before
LLM tutoring generation.

This improves:
- causal explanation quality
- conceptual organization
- engineering realism
- tutoring coherence
"""

def build_reasoning_scaffold(user_query):

    """
    Generates conceptual reasoning structure
    for tutoring responses.
    """

    query = user_query.lower()

    scaffold = []

    # Concept definition questions
    if any(

        keyword in query

        for keyword in [
            "what is",
            "define",
            "explain"
        ]
    ):

        scaffold = [

            "Core concept definition",

            "Underlying mechanism",

            "Signal/circuit behavior",

            "Engineering importance",

            "Failure scenarios or tradeoffs"
        ]

    # Why/how questions
    elif any(

        keyword in query

        for keyword in [
            "why",
            "how"
        ]
    ):

        scaffold = [

            "Root cause",

            "Physical/logical mechanism",

            "Propagation of effect",

            "Engineering consequence",

            "Design implications"
        ]

    # Mathematical/technical questions
    elif any(

        keyword in query

        for keyword in [
            "mathematically",
            "derive",
            "equation"
        ]
    ):

        scaffold = [

            "Relevant equations",

            "Variable definitions",

            "Step-by-step derivation",

            "Engineering interpretation"
        ]

    # Default tutoring structure
    else:

        scaffold = [

            "Concept overview",

            "Technical explanation",

            "Engineering relevance"
        ]

    return scaffold
