import asyncio
import json
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

ROOT = Path(__file__).resolve().parent

async def main():
    params = StdioServerParameters(command=sys.executable, args=[str(ROOT / "server.py")])
    async with stdio_client(params) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            await session.initialize()
            tool, = (await session.list_tools()).tools
            assert tool.name == "look_up_support_playbook"
            assert tool.annotations.readOnlyHint is True
            cases = [
              ("A webhook returned 429. Should we retry?", "found", "hook-429"),
              ("Why am I getting HTTP 401?", "found", "hook-401"),
              ("Onboarding stuck on a missing account ID", "found", "setup-mapping"),
              ("A retry created duplicate records", "found", "hook-duplicate"),
              ("What is our refund policy?", "not_found", None),
              ("I see both 401 and 429", "needs_clarification", None),
              (" ", "invalid_question", None),
            ]
            for question, expected, source in cases:
                response = await session.call_tool(tool.name, {"question": question})
                assert not response.isError, response
                data = response.structuredContent or json.loads(response.content[0].text)
                assert data["status"] == expected, data
                if source:
                    assert data["sources"][0]["id"] == source and data["steps"], data
                print(f"PASS: {expected} | {question}", flush=True)

asyncio.run(main())
