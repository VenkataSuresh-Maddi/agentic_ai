import os, sys, asyncio
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient

load_dotenv()

async def main():
    server_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "server.py")

    client = MultiServerMCPClient({
        "database": {
            "command": sys.executable,
            "args": [server_path],
            "transport": "stdio",
        }
    })

    tools = await client.get_tools()
    model = init_chat_model("google_genai:gemini-3.5-flash-lite", api_key=os.getenv("GOOGLE_API_KEY"))
    agent = create_agent(model, tools=tools)

    result = await agent.ainvoke({"messages": [("user", "Show all student records in vvit")]})
    print(result["messages"][-1].text)

asyncio.run(main())