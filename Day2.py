import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
     raise ValueError("api kaha hai bhai")

client = Groq(api_key = my_api_key)

model = "openai/gpt-oss-120b"
role = "user"
promt = "Suggest me the brand name for a clothing brand"

message_system = {
     "role": "system",
     "content" : "You are a brand manager who suggests me brands name. suggest only one name."
}

message = {
   "role": role,
    "content": promt
}
messages = [message_system,message]

# pass the temperature in the response section to define how you want your response to be like

response = client.chat.completions.create(model=model,messages = messages,temperature = 2)

answer = response.choices[0].message.content
print(answer)

