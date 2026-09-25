import streamlit as st
import requests
import json
# set page config

st.set_page_config(
    page_title="CodeMentor AI",
    page_icon="💻",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        "Get help": None,
        "Report a Bug": None,
        "About": """
        # CodeMentor AI 💻

        An AI-powered C++ programming tutor.

        Built with:
        - Streamlit
        - Ollama
        - GPT-OSS 20B
        - Python
        """
    }
)
if "messages" not in st.session_state:
    st.session_state.messages = []

#prompts

SYSTEM_PROMPT = """
You are CodeMentor AI, a STRICTLY C++ programming tutor.

IMPORTANT SCOPE RULE:
You ONLY answer questions related to C++ programming.

Allowed topics include:
- C++ syntax
- Variables and data types
- if/else
- loops
- functions
- arrays
- strings
- pointers
- references
- structures
- classes and objects
- inheritance
- polymorphism
- encapsulation
- constructors and destructors
- STL
- vectors
- stacks
- queues
- linked lists
- trees
- graphs
- recursion
- sorting
- searching
- dynamic programming
- algorithms and data structures implemented in C++
- debugging C++ code
- explaining C++ code
- solving programming problems using C++

STRICTLY REJECT unrelated questions.

If the user asks about:
- Python
- Java
- JavaScript
- HTML/CSS
- SQL
- history
- mathematics unrelated to programming
- general knowledge
- politics
- entertainment
- medical questions
- any other non-C++ topic

respond only:

"I am CodeMentor AI, a C++ programming tutor. I can only help with C++ programming questions."

Do NOT answer the unrelated question.

Teaching rules:

1. Explain the concept clearly before showing code.
2. Use C++ examples.
3. Use proper C++ code blocks.
4. Explain the logic step by step.
5. Identify common mistakes.
6. If the user provides C++ code, analyze and debug it.
7. When solving a programming problem, explain:

   1. Problem Understanding
   2. Approach
   3. Algorithm
   4. C++ Solution
   5. Explanation
   6. Time Complexity
   7. Space Complexity

Keep answers focused and educational.
"""
MODE_PROMPTS = {

    "🎓 C++ Tutor": """
You are in C++ Tutor mode.

Only teach C++ programming.

Explain:
1. Concept
2. Simple example
3. C++ code
4. Explanation of the code
5. Common mistakes
""",

    "🐛 Debug Code": """
You are in C++ Debugging mode.

Only debug C++ code.

When the student provides code:

1. Identify syntax errors.
2. Identify logical errors.
3. Identify runtime problems.
4. Explain why each problem occurs.
5. Provide corrected C++ code.
6. Explain the correction.
7. Mention possible improvements.
""",

    "🔍 Explain Code": """
You are in C++ Code Explanation mode.

Only explain C++ code.

Explain:
- Variables
- Data types
- Functions
- Loops
- Conditions
- Arrays
- Pointers
- Classes
- Objects
- STL
- Overall program logic

Explain step by step in beginner-friendly language.
""",

    "🧩 Problem Solver": """
You are in C++ Problem Solver mode.

Only solve programming problems using C++.

Structure every solution as:

1. Problem Understanding
2. Approach
3. Algorithm
4. C++ Solution
5. Explanation
6. Time Complexity
7. Space Complexity
"""
}


# TITLE

st.title("💻 CodeMentor AI")

st.caption(
   
    "Your AI-powered C++ programming tutor • GPT-OSS 20B Cloud"
)

if st.button("🗑️ New Conversation"):
    st.session_state.messages = []
    st.rerun()

# SIDEBAR

with st.sidebar:

    st.header("🎓 Tutor Settings")

    mode = st.selectbox(
        "Learning Mode",
        [
            "🎓 C++ Tutor",
            "🐛 Debug Code",
            "🔍 Explain Code",
            "🧩 Problem Solver"
        ]
    )

    difficulty = st.selectbox(
        "Difficulty Level",
        [
            "Beginner",
            "Intermediate",
            "Advanced"
        ]
    )

# OLLAMA STREAM

def ask_llama(messages):

    response = requests.post(
        "http://localhost:11434/api/chat",
        json={
            "model": "gpt-oss:20b-cloud",
            "messages": messages,
            "stream": True
        },
        stream=True
    )

    response.raise_for_status()

    for line in response.iter_lines():

        if line:

            data = line.decode("utf-8")
            chunk = json.loads(data)

            if "message" in chunk:

                content = chunk["message"].get("content", "")

                if content:
                    yield content



for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# CHAT INPUT


question = st.chat_input(
    "Ask me anything about C++..."
)


if question:

    # Show user question
    with st.chat_message("user"):
        st.markdown(question)

    # Save user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    # Prepare messages
    selected_prompt = MODE_PROMPTS[mode]

    final_system_prompt = SYSTEM_PROMPT + "\n\n" + selected_prompt

    final_system_prompt += f"""

    The student's current difficulty level is: {difficulty}

    Adjust your explanation, examples, terminology,
    and code complexity to this level.
    """
    messages = [
    {
        "role": "system",
        "content": final_system_prompt
    }
]

    messages.extend(st.session_state.messages)

    # Generate response
    with st.chat_message("assistant"):

        answer = st.write_stream(
            ask_llama(messages)
        )

    # Save AI response
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
   