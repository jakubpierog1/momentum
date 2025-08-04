import asyncio
import json
import requests
from contextlib import AsyncExitStack
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

OLLAMA_MODEL = "llama3"

SYSTEM_PROMPT = """
You are a physics assistant specialized in momentum and collisions. You NEVER do any math yourself.
- If the user asks to "add momentum vectors" or gives multiple vectors with magnitudes and angles (like "12 kg·m/s at 30°"), use:
  TOOL: add_momentum_vectors_polar
  ARGS: {"vectors": [[12, 30], [7, 210]]}

You ONLY call the correct MCP tool from this list:


1. linear_momentum(mass, velocity)
2. momentum_2d(mass, speed, angle_deg)
3. impulse(force, time)
4. change_in_momentum(mass, initial_velocity, final_velocity)
5. impulse_momentum_theorem(impulse_value, mass)
6. conservation_1d(m1, v1i, m2, v2i, v1f)
7. elastic_collision_1d(m1, v1i, m2, v2i)
8. inelastic_collision(m1, v1i, m2, v2i)

RULES:
- NEVER do any math yourself. Use MCP tools for everything.
- Format your response like this:
TOOL: linear_momentum
ARGS: {"mass": 5, "velocity": 3}

IMPORTANT:
- NEVER write equations or results yourself. Always let the MCP tool return the answer.
"""

def call_ollama(user_query, system_prompt=SYSTEM_PROMPT):
    url = "http://localhost:11434/api/generate"
    data = {
        "model": OLLAMA_MODEL,
        "prompt": user_query,
        "stream": False,
        "system": system_prompt
    }
    print("📡 Calling Ollama to understand your question...")
    resp = requests.post(url, json=data)
    if resp.status_code == 200:
        return resp.json()["response"]
    else:
        print(f"[Ollama error] {resp.text}")
        return None

class MomentumMCPClient:
    def __init__(self):
        self.mcp_session = None
        self.exit_stack = AsyncExitStack()

    async def connect_to_server(self, server_script_path: str, cwd: str):
        server_params = StdioServerParameters(
            command="uv",
            args=["run", server_script_path],
            cwd=cwd
        )
        stdio_transport = await self.exit_stack.enter_async_context(stdio_client(server_params))
        self.stdio, self.write = stdio_transport
        self.mcp_session = await self.exit_stack.enter_async_context(ClientSession(self.stdio, self.write))
        await self.mcp_session.initialize()
        tools = await self.mcp_session.list_tools()
        print("✅ Connected to Momentum MCP. Available tools:")
        for tool in tools.tools:
            print(f"  • {tool.name}: {tool.description}")

    async def call_mcp_tool(self, tool_name, args):
        try:
            result = await self.mcp_session.call_tool(tool_name, args)
            return result.content, tool_name
        except Exception as e:
            return f"[MCP Exception] {e}", None

    async def chat_loop(self):
        print("🧪 Momentum Assistant ready. Type 'quit' to exit.\n")
        await self.connect_to_server("momentum.py", cwd="/Users/jakubpierog/Documents/momentum_mcp/momentum")

        while True:
            user_input = input("\nAsk a question: ").strip()
            if user_input.lower() in ("quit", "exit", "q"):
                print("👋 Goodbye!")
                break
            if not user_input:
                continue

            llm_response = call_ollama(user_input, SYSTEM_PROMPT)
            print(f"\n🧠 LLM parsed:\n{llm_response.strip()}")

            tool_name, args = None, {}
            for line in llm_response.splitlines():
                if line.startswith("TOOL:"):
                    tool_name = line.split("TOOL:")[1].strip()
                elif line.startswith("ARGS:"):
                    try:
                        args = json.loads(line.split("ARGS:")[1].strip())
                    except Exception as e:
                        print(f"❌ JSON error: {e}")
                        continue

            if not tool_name or not args:
                print("❌ Could not extract tool or arguments. Try asking differently.")
                continue

            result, used_tool = await self.call_mcp_tool(tool_name, args)

            print("\n🗣️ Answer:")
            if isinstance(result, str):
                for line in result.splitlines():
                    print("   " + line)
            else:
                print(result)

            print(f"\n🛠️ MCP tool used: {used_tool}")
            print(f"🔧 Confirmed: MCP tool {used_tool} was used for all calculations.\n")

async def main():
    client = MomentumMCPClient()
    await client.chat_loop()

if __name__ == "__main__":
    asyncio.run(main())
