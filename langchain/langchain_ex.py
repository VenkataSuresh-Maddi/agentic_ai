import os 
from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model

model = init_chat_model(
    "google_genai:gemini-3.5-flash-lite",
    api_key = os.getenv("GOOGLE_API_KEY")
)

from langchain_core.prompts import PromptTemplate

simple_template = PromptTemplate(
    input_variables = ["topic"],
    template = "write a 2-3 sentence summary of {topic}"
)

from langchain_core.prompts import ChatPromptTemplate

chat_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful coding tutor. Keep answers short and clear."),
    ("human", "Explain {concept} with a simple Python example."),
])


from langchain_core.output_parsers import StrOutputParser

chain = simple_template | model | StrOutputParser()

print(chain.invoke({"topic:ai agents"}))

chain1 = chat_prompt | model | StrOutputParser()

print(chain1.invoke({"concept:explainable ai"}))