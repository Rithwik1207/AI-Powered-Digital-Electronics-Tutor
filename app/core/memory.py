"""
=========================================================
Memory Management Module
=========================================================

Purpose:
Provides lightweight session-based conversational memory
for the tutoring system.

This module is intentionally designed to remain separate
from retrieval and vector search logic.

Responsibilities:
- User name extraction
- Recent topic tracking
- Weak-topic tracking
- Short-term conversation memory
- Memory context generation for prompts

Design Philosophy:
- Session-only memory
- No vector memory
- No long-term persistence
- Low latency
- Educational-context focused

Used By:
- main.py
- prompts.py

Author: Team Rotor FPV
=========================================================
"""
import re
import streamlit as st


def extract_user_name(user_message):

    patterns = [
        r"my name is (\w+)",
        r"i am (\w+)",
        r"i'm (\w+)"
    ]

    text = user_message.lower()

    for pattern in patterns:

        match = re.search(pattern, text)

        if match:

            name = match.group(1).capitalize()

            st.session_state.user_name = name

            return name

    return None


def update_recent_topics(topic):

    if not topic:
        return

    topics = st.session_state.recent_topics

    if topic in topics:
        topics.remove(topic)

    topics.append(topic)

    st.session_state.recent_topics = topics[-5:]


def update_weak_topics(topic):

    if not topic:
        return

    weak_topics = st.session_state.weak_topics

    weak_topics[topic] = weak_topics.get(topic, 0) + 1

    st.session_state.weak_topics = weak_topics


def update_conversation_memory(role, content):

    st.session_state.conversation_memory.append({
        "role": role,
        "content": content
    })

    st.session_state.conversation_memory = (
        st.session_state.conversation_memory[-16:]
    )


def build_memory_context():

    name = st.session_state.user_name

    recent_topics = st.session_state.recent_topics

    weak_topics = st.session_state.weak_topics

    memory_text = ""

    if name:

        memory_text += (
        "Known Student Information:\n"
        f"- Name: {name}\n"
    )

    if recent_topics:

        memory_text += (
            "\nRecent Topics:\n"
        )

        for topic in recent_topics:

            memory_text += f"- {topic}\n"

    if weak_topics:

        memory_text += (
            "\nTopics Requiring Reinforcement:\n"
        )

        sorted_topics = sorted(
            weak_topics.items(),
            key=lambda x: x[1],
            reverse=True
        )

        for topic, count in sorted_topics[:5]:

            memory_text += (
                f"- {topic} ({count})\n"
            )

    return memory_text