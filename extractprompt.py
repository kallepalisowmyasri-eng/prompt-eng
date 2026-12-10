from dotenv import load_dotenv
from groq import Groq

load_dotenv()


client = Groq()

messages = [
    {
      "role": "system",
        "content": """You are an information extraction assistant.
        Extract names, dates, and amounts from the given message.
        Return the information in valid JSON format.

        Example:
        user: John paid Rs.500 on 10 December 2026.
        assistant:
        {"name":"John","date":"10 December 2026","amount":"Rs.500"}"""
    },  
    
    

    ]

while True:
    print(">>>", end='')
    user_input = input()

    messages.append({
        "role": "user",
        "content": user_input
    })

    resp = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        temperature=0.7,
        top_p=0.9,
        max_tokens=200,
    )

    messages.append({
        "role": "assistant",
        "content": resp.choices[0].message.content
    })

    print(resp.choices[0].message.content)