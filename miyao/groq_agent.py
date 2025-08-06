import asyncio
from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.mcp import MCPTools
from dotenv import load_dotenv
load_dotenv()

# 1. Use the exact path the server is mounted on
REMOTE_MCP_URL = "https://ravenmcp.onrender.com/mcp/"

async def run_groq_agent(prompt: str):
    mcp_tools = MCPTools(url=REMOTE_MCP_URL, transport="streamable-http")
    await mcp_tools.connect()

    agent = Agent(
        model=Groq(id="llama3-70b-8192"),
        tools=[mcp_tools],
        markdown=True,
    )
    await agent.aprint_response(prompt, stream=True)
    await mcp_tools.close()

if __name__ == "__main__":
    asyncio.run(
        run_groq_agent(
            "Post a tweet randomly , and then read waht is  the leatest post from elon musk."
        )
    )