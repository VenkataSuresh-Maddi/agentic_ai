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

# step 2 - define the prompt template
from langchain_core.prompts import PromptTemplate 
# PromptTemplate creates a reusable string prompt with {placeholders}
# input_variables lists the placeholder names that will be filled at runtime
chat = PromptTemplate(
    input_variables=["topic"],
    template = "explain the concept of {topic} in 2-3 lines"
)

# step 3 - build the chain (LCEL pipeline)
from langchain_core.output_parsers import StrOutputParser 
# the pipe (|) operator connects steps: prompt -> model -> output parser
# StrOutputParser extracts the plain text string from the model's AIMessage response
chain = chat | model | StrOutputParser()

# step 4 - invoke the chain and print the output
# invoke() passes the input dict to fill {topic}, runs the model, and returns the parsed string
result = chain.invoke({"topic" : "gen ai"})

print(result)