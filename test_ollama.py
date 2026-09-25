import ollama

response = ollama.chat(
    model="gpt-oss:20b-cloud",
    messages=[
        {
            "role": "user",
            "content": "Explain what a C++ pointer is in simple terms."
        }
    ]
)

print(response["message"]["content"])