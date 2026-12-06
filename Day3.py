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

 # 3 types of promt

promt1 = "Hello"
promt2 = "Explain time travel in brief"
promt3 = "Write a 300 word essay on machine learning"

promts =[promt1,promt2,promt3]

for promt in promts:
    message ={
        "role" : role, 
        "content" :promt 
    }

    messages = [message]
    response = client.chat.completions.create(model=model , messages = messages , max_token = 200)

    usage = response.usage
    print(f"promt:{promt} --> completion_tokens: {usage.completion_tokens} Finish Reason: {response.choices[0].finish_reason}")

