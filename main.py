from openai import OpenAI
from dotenv import load_dotenv
from Prompting.Sructured import SYSTEM_PROMPT

load_dotenv()

client = OpenAI()

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": """Hey how I can you solve the problem of e = mc^2"""},
    ]
)

print(response.choices[0].message.content)