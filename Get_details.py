import ollama

response = ollama.chat(
    model="moondream",
    messages=[
        {"role": "user", "content": "Describe the image", "images": ["./first_frame.jpg"]}
    ],
)

print(response["message"]['role'])
print(response["message"]['content'])