"""
=========================================================
COURSE MANAGER MODULE
=========================================================

Purpose:
--------
Defines the Digital Electronics curriculum and
manages topic progression.

Responsibilities:
-----------------
- Store course sequence
- Track learning progression
- Return current topic
- Advance topic index
- Report course length

Current Curriculum:
-------------------
1. Boolean Algebra
2. Logic Gates
3. Karnaugh Maps
4. Combinational Circuits
5. Sequential Logic
6. Flip-Flops
7. Registers
8. Counters
9. Finite State Machines
10. Memory Systems

Project Role:
-------------
Educational Progression Layer

=========================================================
"""
# Course Manager for Digital Electronics which defines the course structure and tracks student progress
DIGITAL_ELECTRONICS_COURSE = [
    "Boolean Algebra",
    "Logic Gates",
    "Karnaugh Maps",
    "Combinational Circuits",
    "Sequential Logic",
    "Flip-Flops",
    "Registers",
    "Counters",
    "Finite State Machines",
    "Memory Systems"
]

COURSE_OBJECTIVES = {

    "Boolean Algebra": [
        "Understand what Boolean Algebra is",
        "Understand why digital systems use it",
        "Learn basic logical operators",
        "Relate Boolean expressions to circuits"
    ],

    "Logic Gates": [
        "Understand AND, OR, NOT gates",
        "Learn gate symbols and truth tables",
        "Understand gate behavior",
        "Relate gates to Boolean expressions"
    ],

    "Karnaugh Maps": [
        "Understand logic simplification",
        "Learn K-Map grouping",
        "Reduce Boolean expressions",
        "Improve circuit efficiency"
    ],

    "Combinational Circuits": [
        "Understand combinational logic",
        "Learn common building blocks",
        "Analyze circuit behavior",
        "Design simple circuits"
    ],

    "Sequential Logic": [
        "Understand memory in digital systems",
        "Learn state-dependent behavior",
        "Differentiate sequential and combinational logic",
        "Understand timing concepts"
    ],

    "Flip-Flops": [
        "Understand bistable storage",
        "Learn common flip-flop types",
        "Understand clocked operation",
        "Analyze state transitions"
    ],

    "Registers": [
        "Understand data storage",
        "Learn register operations",
        "Understand shifting and loading",
        "Apply registers in systems"
    ],

    "Counters": [
        "Understand counting circuits",
        "Learn synchronous and asynchronous counters",
        "Analyze count sequences",
        "Apply counters in designs"
    ],

    "Finite State Machines": [
        "Understand state-based design",
        "Learn state transitions",
        "Analyze FSM behavior",
        "Design simple FSMs"
    ],

    "Memory Systems": [
        "Understand digital memory",
        "Learn memory hierarchy concepts",
        "Differentiate RAM and ROM",
        "Understand memory applications"
    ]
}

# Each student will have a progress index that starts at 0 and increments as they complete topics. The course manager provides functions to get the current topic, advance to the next topic, and check if the course is completed.

def get_current_topic(progress_index):

    if progress_index < len(DIGITAL_ELECTRONICS_COURSE):
        return DIGITAL_ELECTRONICS_COURSE[
            progress_index
        ]
    return None

# Returns True if the student has completed all topics in the course, False otherwise

def advance_topic(progress_index):
    return progress_index + 1

# Returns the total number of topics in the course, which can be used to check for completion

def get_course_length():

    return len(DIGITAL_ELECTRONICS_COURSE)

def get_topic_objectives(topic):

    return COURSE_OBJECTIVES.get(
        topic,
        []
    )