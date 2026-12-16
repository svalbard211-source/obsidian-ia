# Obsidian for AI

[Français](README.md) · **English**

A tool that lets your AI **read and write notes in your Obsidian vault**, and never step outside that folder.

Say "Save this idea in Obsidian" or "What did I write about my travel plans?", and the AI does it.

It plugs into [Open WebUI](https://github.com/open-webui/open-webui), a free chat interface that runs on your computer. It works with local models (free, through Ollama) or with ChatGPT, Claude, Gemini and Mistral through an **API key** (pay-as-you-go, separate from a regular subscription).

## What the AI can do

| Action | Example request |
|---|---|
| Create a note | "Put my shopping list in Obsidian" |
| Append to a note | "Add this at the end of my Ideas note" |
| Read a note | "Read my budget note and summarize it" |
| Find notes | "Which notes are about holidays?" |

New notes go into a "From AI" folder of your vault (configurable), with the date in the name. The tool never deletes anything.

## Safety

- The AI only sees your vault. Any path that leads outside it is refused.
- Hidden folders (`.obsidian`, `.git`) are off limits.
- A switch in the settings makes the vault read-only.

## Install (2 minutes)

1. In Open WebUI, go to **Workspace → Tools**, click **+**. Name it **Obsidian** (and give the ID `obsidian` if asked), delete the sample code and paste the whole content of [`obsidian_tool.py`](obsidian_tool.py). Click **Save**.
2. Click the tool's **gear** icon and fill in **vault_path** with the path of your vault, e.g. `C:\Users\you\Documents\MyVault` or `/home/you/MyVault`. Save.
3. In a chat, turn on the **Obsidian** tool (the **+** button or tools icon under the message box). Done.

If Open WebUI runs in Docker, it can't see your folders by default. Recreate the container with your vault added (your chats are kept in the `open-webui` volume):

```
docker rm -f open-webui
docker run -d -p 3000:8080 -v open-webui:/app/backend/data -v "/path/to/your/vault:/vault" --name open-webui ghcr.io/open-webui/open-webui:main
```

Then put `/vault` in **vault_path**.

Tip: if the AI doesn't use the tool, open the model settings and set **Function Calling** to **Native**.

## Settings

| Setting | What it does | Default |
|---|---|---|
| `vault_path` | Path of the Obsidian vault | empty (required) |
| `default_folder` | Folder for new notes | `From AI` |
| `allow_writing` | Allow writing | on |

## Using Claude Desktop instead of Open WebUI?

You don't need this tool: the official "filesystem" server does the same job. In Claude Desktop, open **Settings → Developer → Edit Config**. If the file is empty, paste what follows; if it already has `"mcpServers"`, only add the `"obsidian"` block inside it. On Windows, double every `\` in the path (e.g. `C:\\Users\\you\\MyVault`).

```json
{
  "mcpServers": {
    "obsidian": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/your/vault"]
    }
  }
}
```

You need [Node.js](https://nodejs.org) installed. Restart Claude Desktop. Note: that server can also read the vault's hidden folders.

## Check that it works (optional)

```
pip install pydantic
python3 tests/test_obsidian_tool.py   (python on Windows)
```

## License

[MIT](LICENSE): free to use, change and share.
