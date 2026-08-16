import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("api key not found")

client = Groq(api_key=my_api_key)

model = "llama-3.3-70b-versatile"


def llm_call(messages):
    response_format = {
        "type": "json_object"
    }

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        response_format=response_format,
        max_tokens=2000
    )

    answer = response.choices[0].message.content

    return json.loads(answer)