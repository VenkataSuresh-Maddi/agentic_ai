from langchain_core import messages
import os 
import math
from dotenv import load_dotenv
load_dotenv()

# step 1 -  load the chat model
from langchain.chat_models import init_chat_model 
model = init_chat_model(
    "google_genai:gemini-3.5-flash-lite",
    api_key = os.getenv("GOOGLE_API_KEY")
)

# step 2 - define the tools 
from langchain_core.tools import tool
#tool is the decorator which is used to define the tools
#tool enables the dataaccess to the llm. it enables the realtime data and the realworld actions 
#by reading the docstrings the llm understands which tool has to call based on the query and the description of the tool 
@tool 
def add(a:float,b:float)->float:
    """ add two numbers together. use for add the operations"""
    return a + b
@tool 
def substract(a:float,b:float)->float:
    """ substract two numbers together. use for substract the operations"""
    return a - b
@tool 
def multiply(a:float,b:float)->float:
    """ multiply two numbers together. use for multiply the operations"""
    return a * b
@tool 
def divide(a:float,b:float)->float:
    """ divide two numbers together. use for divide the operations"""
    return a / b


#step 3 - defining the agent 
from langchain.agents import create_agent 
# create_agent helps to built a full reAct loop 
# here the agent will have 
# the LLM (which is the brain ) the tools (which are the hands to do the work )
# reason -> act(call tool) -> observe -> repeat 
# this loop continuous until the correct result is found 

agent = create_agent(
    model = model,
    tools = [add,substract,multiply,divide]
)

#step 4 - asking the questions 
def run_agent(question: str):
    """Run the agent and print a clean, beginner-friendly execution trace."""

    print(f"\n User: {question}")
    print("-" * 60)

    result = agent.invoke({
        "messages": [("user", question)]
    })

    print(" Clean Agent Execution Trace")
    print("-" * 60)

    step = 1

    for msg in result["messages"]:

        # 1. Human message = original user question
        if msg.type == "human":
            print(f"{step}. User asked:")
            print(f"   {msg.content}")
            step += 1

        # 2. AI message with tool_calls = agent decided to use a tool
        elif msg.type == "ai" and getattr(msg, "tool_calls", None):
            for tool_call in msg.tool_calls:
                tool_name = tool_call["name"]
                tool_args = tool_call["args"]

                print(f"{step}. Agent decision:")
                print(f"   I need to use the tool: {tool_name}")
                print(f"   Tool input: {tool_args}")
                step += 1

        # 3. Tool message = result returned by the tool
        elif msg.type == "tool":
            print(f"{step}. Tool observation:")
            print(f"   Tool returned: {msg.content}")
            step += 1

        # 4. Final AI message = final response to user
        elif msg.type == "ai" and msg.content:
            print(f"{step}. Final answer:")
            print(f"   {msg.content}")
            step += 1

    print("=" * 60)



run_agent("what is the 42+55?")

run_agent("what is 15 multiplies by the 8 and then divided by the 3?")

run_agent("i have the rectangle its height and width are the 10 and 20 find the area of the rectangle ?")