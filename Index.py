from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "you are an expert of maths and resonning and only answer the question related to it"},
        {"role": "user", "content": "hey!, what heppened today in chennai in it sector"},
    ]
)

print(response.to_json())