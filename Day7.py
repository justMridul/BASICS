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

promt = "Explain how ai agents work"

message ={
    "role": "user",
    "content":promt

}

messages = [message]

# response without streaming
#response = client.chat.completions.create(model = model  , messages = messages)

stream = client.chat.completions.create(model = model , messages = messages , stream = True)

for chunk in stream:
    content = chunk.choices[0].delta.content

    if content:
      print(content , end = "",flush = True) # flush = true means turant print kar do chunk ko wait mat krna


