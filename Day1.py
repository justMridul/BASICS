import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
   raise ValueError("api key kha hai bhai")

client = Groq(api_key = my_api_key)

model = "openai/gpt-oss-120b"
role = "user"
promt = "who is virat kohli"

message = {
   "role": role,
    "content": promt
}
messages = [message]
response = client.chat.completions.create(model=model,messages = messages)
print(response)

