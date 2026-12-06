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

#tools:

#too1

def get_product_price(product):
   if product =="i phone 17":
       return 10000
   elif product == 'i phone 15': 
       return 8000
   else:
       return 0

#tool2 
def cal(expression):
    try:
        return eval(expression)
    except:
        return "calc error!"


role ="user"

system_prompt ="""
 You are a shopping assistant

 You have these tools:
 def get_product_price(product)
 def cal(expression)

 IMPORTANT:
 call tools exactly like this example
 Action: get_product_price("i phone 17)
 Action: cal("5000 - 10000")

 Never write:
 get_product_price(product = "i phone 17")
 cal(expression = "5000-1000)

 Follow these rules:
 1- Decide what you need to do next
 2- call only one tool at a time
 3- after writing an action stop immideately
 4 - never invent or guess a tool's result
 5 - wait until you recieve and observation
 6 - When the task is complete return the answer

 Format:

  Thought:
  what do you need to do
  action: tool_name(argument)

  when finished:
 final answer: your answer

"""

# --- Agent Loop ---

def run_agent(user_query, max_steps=5):
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_query}
    ]

    for step in range(max_steps):
        response = client.chat.completions.create(
            model=model,
            messages=messages,
            stop=["Observation:"]  # Prevents the LLM from hallucinating tool outputs
        )
        
        reply = response.choices[0].message.content
        print(f"\n--- Step {step + 1} ---\n{reply}")
        messages.append({"role": "assistant", "content": reply})

        # Check if finished
        if "Final Answer:" in reply:
            return reply.split("Final Answer:")[-1].strip()

        # Parse Action: tool_name("argument")
        match = re.search(r'Action:\s*(\w+)\(["\'](.+?)["\']\)', reply)
        if match:
            tool_name, arg = match.groups()
            if tool_name in tools:
                result = tools[tool_name](arg)
                observation = f"Observation: {result}"
                print(observation)
                messages.append({"role": "user", "content": observation})
            else:
                messages.append({"role": "user", "content": f"Observation: Unknown tool '{tool_name}'"})
        else:
            messages.append({"role": "user", "content": "Observation: Invalid format. Use Action: tool_name(\"arg\") or Final Answer:"})

    return "Agent stopped: reached max steps."

# --- Test Run ---
answer = run_agent("How much more expensive is the iPhone 17 compared to the iPhone 15?")
print("\nResult:", answer)