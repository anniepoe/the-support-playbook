# The Support Playbook

A small example of a safer support assistant: find one relevant troubleshooting entry, show the source, and return no answer or ask for clarification when the playbook doesn't justify one. The example company and all content are fictional.

## Two ways to try it

**Browser preview:** Open `index.html` in a normal browser tab. It's a self-contained, no-network preview of the lookup behavior, not a live conversation with a model. Try the example buttons or type a question. “What is the refund policy?” tests the no-answer path.

**Actual MCP:** This Python server registers exactly one read-only tool, `look_up_support_playbook`, and uses standard input/output (stdio). It does not need an API key.

1. Install Python 3.11+ and create a virtual environment: `python -m venv .venv`.
2. Activate the environment and install: `python -m pip install -r requirements.txt`.
3. Run `python test_mcp.py` to exercise the actual MCP connection, tool discovery and calls.
4. In an MCP-compatible desktop client supporting stdio, set the server command to the absolute path of the virtual environment's Python executable and its sole argument to the absolute path of `server.py`. Start the client and ask it to use the playbook tool for a webhook 429. The server started by itself waits for a client rather than opening a webpage.

The browser and server both use the same fictional runbook data, with simple keyword matching. There is no inference, production data, or write operation. Rebuild the preview with `python build_preview.py` after editing the content.

## Where to put it

- **GitHub repository:** Source, tests, documentation and demo build. A private repo is the simplest review stage.
- **GitHub Pages or Cloudflare Pages:** Publish the static HTML (rename/copy it as `index.html` in the chosen publish directory). Link it from the portfolio when ready. No backend is needed for this browser preview.
- **Live MCP for a remote AI client:** Static hosting cannot run the Python service. A real remote deployment is a later step: choose an approved runtime and client, set up authentication and least-privilege document access, and test access with real roles before connecting any client content.

No accounts, hosting or external services are configured by this bundle.

Live browser demo: https://anniepoe.pages.dev/support-playbook/
