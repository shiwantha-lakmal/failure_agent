import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables from .env file
load_dotenv(override=True)

open_ai_key = os.getenv('OPENAI_API_KEY')

if open_ai_key:
    print(f"OpenAI API Key: '{open_ai_key}'")
else:
    raise ValueError("OpenAI API Key not set")

openai_client = OpenAI()
message = [{"role":"user","content":"What is your hobby?"}]

resource = openai_client.responses.create(
    model="gpt-4o-mini",
    input=message
)
print(resource.output[0].content[0].text)