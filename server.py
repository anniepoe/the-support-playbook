"""Read-only MCP server for fictional support data. No network, credentials, or model calls."""
import json
from pathlib import Path

from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations

DATA = json.loads(Path(__file__).with_name("playbook.json").read_text(encoding="utf-8"))
mcp = FastMCP("Support Playbook Demo")

def lookup(question: str) -> dict:
    q = question.strip().lower()
    if not q or len(q) > 400:
        return {"status": "invalid_question", "answer": "Enter a question of 1 to 400 characters."}
    matches = [d for d in DATA if any(pattern in q for pattern in d["patterns"])]
    if not matches:
        return {"status": "not_found", "answer": "I couldn't find a supported answer in this playbook.", "sources": []}
    if len(matches) > 1:
        return {"status": "needs_clarification", "answer": "I found more than one possible issue. Ask about one at a time.", "sources": [{"id": d["id"], "title": d["title"]} for d in matches]}
    d = matches[0]
    return {"status": "found", "answer": d["decision"], "steps": d["steps"], "owner": d["owner"], "sources": [{"id": d["id"], "title": d["title"], "location": d["location"]}]}

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False))
def look_up_support_playbook(question: str) -> dict:
    """Find troubleshooting guidance and a source in the fictional support playbook. Does not perform actions."""
    return lookup(question)

if __name__ == "__main__":
    mcp.run(transport="stdio")
