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


def llm_res(promt):
    message ={
        "role":"user",
        "content":promt
    }
    messages = [message]
    response = client.chat.completions.create(model = model , messages = messages)

    ans = response.choices[0].message.content

    return ans


##bad_promt =""""
# This is a user complaint:
 #My laptop is not working
 #classify this
#"""
#print(llm_res(bad_promt))


good_promt ="""
 You are a support assistant at a laptop company.
 You have to classify the issue in a category
 this is a user complaint:
 My laptop is not turning on
"""

print(llm_res(good_promt))