from dotenv import load_dotenv
from groq import Groq

load_dotenv()


client = Groq()

messages = [
    {
      "role": "system",
        "content": """You are a mathematical reasoning assistant.
        Solve word problems step by step.
        Verify the calculations and provide the final answer.

        Example:
        user: Ravi has 10 apples and buys 5 more. He gives away 3.
        assistant:
        step1-> 10 + 5 = 15
        step2-> 15 - 3 = 12
        result-> 12"""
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