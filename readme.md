
# CodeMentor AI

An AI-powered C++ programming tutor built using
Python, Streamlit, Ollama, and GPT-OSS 20B.

CodeMentor AI provides an interactive learning
environment that helps students understand programming
concepts, debug code, and solve algorithmic problems
through task-specific prompting and streaming LLM
responses.

## Project Objectives

- Make C++ programming easier to understand.
- Explore LLM-based educational applications.
- Implement task-specific system prompting.
- Generate structured programming explanations.
- Integrate language models into interactive applications.

## Key Features

- Four specialized learning modes
- Three difficulty levels
- Interactive chat interface
- Streaming LLM responses
- C++-focused system prompting
- Conversation reset functionality
- Algorithm and complexity explanations

## Learning Modes

| Mode | Functionality |
|---|---|
| C++ Tutor | Concept explanations and examples |
| Debug Code | Identifies potential programming errors |
| Explain Code | Step-by-step code explanations |
| Problem Solver | Algorithms, solutions and complexity analysis |

## Difficulty Levels

- Beginner
- Intermediate
- Advanced

## System Architecture

```mermaid
flowchart TD
    A[User Input] --> B[Streamlit Interface]
    B --> C[Learning Mode and Difficulty]
    C --> D[System Prompt]
    D --> E[Ollama Chat API]
    E --> F[GPT-OSS 20B]
    F --> G[Streaming Response]
    G --> B
```

## Technical Methodology

### Task-Specific Prompting

The application constructs system prompts based on
the selected learning mode and difficulty level.

Each mode guides the language model toward a
specific educational response format.

### Domain-Specific Scope

The assistant is instructed to focus on C++
programming topics through system prompts.

This provides prompt-based scope control rather
than guaranteed enforcement.

### Streaming Inference

Responses are streamed through the Ollama API,
allowing users to view generated text progressively
instead of waiting for the complete response.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Streamlit | Interactive web interface |
| Ollama | LLM integration |
| GPT-OSS 20B | Language model |
| Requests | API communication |

## Model Configuration

The current application uses:

`gpt-oss:20b-cloud`

The application interface runs locally, while
the configured cloud model requires access
to Ollama's cloud inference service.

## Project Structure

```text
CodeMentor-Ai/
├── app.py
├── test_ollama.py
├── .streamlit/
├── .gitignore
└── README.md
```

## Installation

### Clone the Repository

```bash
git clone https://github.com/Samina-006/CodeMentor-Ai.git
cd CodeMentor-Ai
```

### Create a Virtual Environment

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

### Install Dependencies

```bash
pip install streamlit requests ollama
```

### Configure Ollama

Install Ollama and ensure its service is running.

Configure access to the required model:

`gpt-oss:20b-cloud`

Cloud model access may require authentication
and an internet connection.

### Run the Application

```bash
streamlit run app.py
```

Open http://localhost:8501 in your browser.

## Example Queries

- Explain pointers in C++ using simple examples.
- What is the difference between arrays and vectors?
- Identify potential errors in this C++ program.
- Solve the Two Sum problem using C++.
- Explain the time complexity of merge sort.

## Experimental Evaluation

Future evaluation will focus on:

- Generated code correctness
- Explanation quality
- Response latency
- Prompt adherence
- Handling of unrelated questions
- Performance across difficulty levels

Formal benchmark results have not yet been
established.

## Current Limitations

- Generated code may contain errors.
- System prompting does not guarantee strict
  adherence to C++ topics.
- The application does not currently execute
  or independently validate generated code.
- Response quality depends on the language model.
- Cloud inference requires service availability.

## Future Work

- Automated code execution and validation
- Syntax highlighting
- Multiple model support
- Persistent conversation history
- Programming quizzes
- Student progress tracking
- Systematic LLM evaluation
- Fully local inference configuration

## Learning Outcomes

This project explores:

- Large Language Model integration
- Prompt engineering
- Domain-specific AI assistants
- Streaming response generation
- API integration
- Interactive AI application development

## Author

**Samina Shahid**

BS Computer Science | Focus in Artificial Intelligence

Quaid-i-Azam University, Islamabad, Pakistan

[GitHub](https://github.com/Samina-006)

## Disclaimer

This project is intended for educational and
experimental purposes. AI-generated code and
explanations should be independently verified.
