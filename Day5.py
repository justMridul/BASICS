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

from pydantic import BaseModel
class Ticket:
    name: str
    email: str
    issue: str

    schema = Ticket.model_json_schema()

    response_format={
        "type" : "json_object"

    }

    system_promt =f"""
 This is a ticket. Please extract personal information from this.
 {schema}
"""
    message ={
    "role": system,
    "content": system_promt
}

text = "My name is Mridul Tripathi. I bought and i phone from your store "
"and it stopped working for some reason.My address is Delhi , " 
"my email is abc@gmail.com and my phone number is 8878721340"





messages = [message]
response = client.chat.completions.create(model = model, messages = messages)

answer = response.choices[0].message.content

print(answer)