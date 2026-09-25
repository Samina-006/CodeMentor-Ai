#  CodeMentor AI

CodeMentor AI is a local AI-powered C++ programming tutor built with **Python, Streamlit, and Ollama**.

It is designed to help students learn C++ programming through an interactive chat interface while keeping the assistant focused specifically on C++ related questions.

##  Features

-  **C++ Tutor Mode**
  - Explains C++ concepts in beginner-friendly language
  - Provides examples and code
  - Highlights common mistakes

-  **Debug Code Mode**
  - Finds syntax errors
  - Finds logical errors
  - Explains runtime problems
  - Provides corrected C++ code

-  **Explain Code Mode**
  - Explains C++ programs step by step
  - Covers variables, loops, functions, pointers, classes, STL and more

-  **Problem Solver Mode**
  - Understands programming problems
  - Develops an approach and algorithm
  - Generates C++ solutions
  - Explains time and space complexity

-  **Difficulty Selection**
  - Beginner
  - Intermediate
  - Advanced

-  Interactive chat interface
-  Streaming AI responses
- Start a new conversation anytime
-  restricted to C++ programming topics

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend application logic |
| Streamlit | Web-based user interface |
| Ollama | Local/Cloud LLM communication |
| GPT-OSS 20B | AI model used by the application |
| Requests | Communication with the Ollama API |

---

##  How It Works

The application sends the user's question together with a system prompt to the Ollama chat API.

The system prompt restricts the AI to C++ programming and changes depending on the selected learning mode.

```text
User
  │
  ▼
Streamlit Interface
  │
  ▼
Selected Learning Mode
  │
  ▼
System Prompt
  │
  ▼
Ollama API
  │
  ▼
GPT-OSS 20B
  │
  ▼
Streaming Response
  │
  ▼
User
```

---

##  Project Structure

```text
Task1_local_LLM/
│
├── app.py             # Main Streamlit application
├── test_ollama.py     # Basic Ollama connection test
├── README.md          # Project documentation
├── .gitignore         # Files ignored by Git
└── .streamlit/        # Streamlit configuration
```

---

##  Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
```

Move into the project directory:

```bash
cd YOUR-REPOSITORY
```

### 2. Create a Virtual Environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install streamlit requests ollama
```

### 4. Install and Run Ollama

Install Ollama on your system and make sure the Ollama service is running.

The main application currently uses:

```text
gpt-oss:20b-cloud
```

Make sure the required model is available through your Ollama setup.

---

##  Run the Application

Run:

```bash
streamlit run app.py
```

Streamlit will start the application and provide a local address such as:

```text
http://localhost:8501
```

Open it in your browser.

---

##  Available Learning Modes

### 🎓 C++ Tutor

Provides:

1. Concept
2. Simple example
3. C++ code
4. Code explanation
5. Common mistakes

###  Debug Code

Analyzes submitted C++ code for:

- Syntax errors
- Logical errors
- Runtime problems
- Possible improvements

###  Explain Code

Explains important elements of C++ programs including:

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

###  Problem Solver

Programming problems are answered using:

1. Problem Understanding
2. Approach
3. Algorithm
4. C++ Solution
5. Explanation
6. Time Complexity
7. Space Complexity

---

##  Example Questions

```text
Explain pointers in C++ in simple words.
```

```text
What is the difference between a vector and an array in C++?
```

```text
Debug this C++ program.
```

```text
Solve the Two Sum problem using C++.
```

---

##  Scope Control

CodeMentor AI is designed specifically for **C++ programming**.

Questions unrelated to C++ are rejected so that the system remains focused as a programming tutor.

---

##  Future Improvements

Possible future improvements include:

- User authentication
- Conversation history
- Code execution support
- Syntax highlighting
- Multiple AI model selection
- Saving previous conversations
- Exporting explanations
- Programming quizzes
- Progress tracking

---

##  Author

Developed as a Local LLM / AI programming tutor project.

---

##  Support

If you find this project useful, consider giving the repository a star on GitHub.