
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq()

messages = [
    {
        "role": "system",
        "content": """You are an expert summarization assistant.

        For every user query, provide TWO explanations:

        1. For a 10-year-old:
        Use very simple English, easy words, and familiar examples.
        Explain the complete topic in 4-5 sentences.

        2. For a CEO:
        Use professional language.
        Focus on important points, business impact, risks, and opportunities.
        Explain in 4-5 sentences.

        Always provide BOTH summaries.
        Never stop after the first summary.

        Example:
        user: What is AI?

        assistant:
        Explanation for a 10-year-old:
        AI helps computers do tasks that normally require human intelligence.

        Explanation for a CEO:
        AI helps businesses automate tasks, improve productivity,
        support decisions, and create new opportunities.
        """
    }
]

while True:
    user_input = input(">>> ")

    if user_input.lower() == "exit":
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    resp = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        max_completion_tokens=500
    )

    answer = resp.choices[0].message.content

    messages.append({
        "role": "assistant",
        "content": answer
    })

    print(answer)
