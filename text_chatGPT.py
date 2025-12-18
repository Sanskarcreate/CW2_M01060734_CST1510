
from groq import Groq
client = Groq(api_key="Add_Your_api_key_here")

prompt = ("Hello, how are you?")

completion = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {"role": "developer", "content": "You are a helpful assistant."},
        {"role": "user", "content": prompt}
    ]
)

print(completion.choices[0].message.content)