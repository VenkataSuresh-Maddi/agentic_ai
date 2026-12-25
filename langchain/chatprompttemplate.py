import os 
from dotenv import load_dotenv 

# load environment variables (GOOGLE_API_KEY) from .env
load_dotenv()    

# step 1 - load the chat model
from langchain.chat_models import init_chat_model 

model = init_chat_model(
    "google_genai:gemini-3.5-flash-lite",
    api_key = os.getenv("GOOGLE_API_KEY")
)

# step 2 - define the chat prompt template
from langchain_core.prompts import ChatPromptTemplate
# ChatPromptTemplate structures multi-role messages (system, user/human, ai) for chat models
# here from_messages are used because we are passing more that one argument so we have to place them in the list 
chat = ChatPromptTemplate.from_messages([
    ("system","You are a helpful assistant."),
    ("user","tell me the summary of the {topic}")
])

# step 3 - build the chain (LCEL pipeline)
from langchain_core.output_parsers import StrOutputParser 
# the pipe (|) operator connects steps: chat prompt -> model -> output parser
# StrOutputParser extracts the plain text string from the model's AIMessage response
chain = chat | model | StrOutputParser() 

# step 4 - invoke the chain and print the output
# invoke() fills {topic} in the user message, sends all messages to the model, and returns the string
print(chain.invoke({"topic:python"}))