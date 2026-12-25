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

from langchain_core.chat_history import InMemoryChatMessageHistory

memory = InMemoryChatMessageHistory()

from langchain_core.messages import HumanMessage, AIMessage 

memory.add_message(HumanMessage(content="Hi, my name is Suresh"))
memory.add_message(AIMessage(content="Nice to meet you, Suresh! LangChain is a great choice."))
memory.add_message(HumanMessage(content="What tools should I learn first?"))
memory.add_message(AIMessage(content="Start with PromptTemplates and simple chains, then move to tools and agents."))

from langchain_core.prompts import ChatPromptTemplate

# The "placeholder" slot is where the stored messages get injected into the
# prompt, so the model can SEE the earlier conversation.
chat_with_memory = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful tutor. Use the conversation history to personalize your responses."),
    ("placeholder", "{history}"),   # past messages get dropped in here
    ("human", "{question}"),
])

from langchain_core.output_parsers import StrOutputParser 

chain_with_memory = chat_with_memory | model | StrOutputParser()

# We pass the stored history in alongside the new question.
# Watch the model correctly recall the name "Suresh" — that's "memory".
result = chain_with_memory.invoke({
    "history": memory.messages,
    "question": "What was my name again?"
})
print("=== Memory-Aware Response ===")
print(result)
print()

