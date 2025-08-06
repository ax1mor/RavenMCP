import asyncio
from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.mcp import MCPTools, MultiMCPTools
from dotenv import load_dotenv

# Load environment variables (e.g., API keys)
load_dotenv()

# Define the MCP server URL(s) as a list for flexibility
REMOTE_MCP_URLS = ["https://ravenmcp.onrender.com/mcp/"]

async def run_groq_agent(prompt: str, urls: list[str]):
    """
    Run an agent with the Groq model, choosing between MCPTools or MultiMCPTools based on the number of URLs.
    
    Args:
        prompt (str): The prompt to send to the agent.
        urls (list[str]): List of MCP server URLs.
    """
    if len(urls) == 1:
        # Single URL: Use MCPTools
        mcp_tools = MCPTools(url=urls[0], transport="streamable-http")
        await mcp_tools.connect()
        tools = [mcp_tools]
    else:
        # Multiple URLs: Use MultiMCPTools
        multi_mcp_tools = MultiMCPTools(
            urls=urls,
            urls_transports=["streamable-http"] * len(urls)
        )
        await multi_mcp_tools.connect()
        tools = [multi_mcp_tools]

    # Initialize the agent with the unchanged Groq model
    agent = Agent(
        model=Groq(id="llama3-70b-8192"),
        tools=tools,
        markdown=True,
    )

    # Execute the prompt and stream the response
    await agent.aprint_response(message=prompt, stream=True, markdown=True)

    # Clean up by closing the connection
    if len(urls) == 1:
        await mcp_tools.close()
    else:
        await multi_mcp_tools.close()

if __name__ == "__main__":
    # Run the agent with the original prompt and single URL
    asyncio.run(
        run_groq_agent(
            "Post a tweet randomly  do not delete the post at the end , and then read waht is  the leatest post from elon musk.",
            urls=REMOTE_MCP_URLS
        )
    )