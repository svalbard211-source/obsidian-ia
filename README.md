# Obsidian for AI

**Talk to your Obsidian notes.**

Let your AI save, read and search your vault. It can't touch anything outside it, and it never deletes.

> **You:** Save this idea in Obsidian: a weekly review every Sunday evening.
> **AI:** Done. I created *From AI/2026-01-15 Weekly review.md*.
>
> **You:** What did I write about my trip to Japan?
> **AI:** You have 3 notes on it. The latest one lists Kyoto, Nara and...

Works in [Open WebUI](https://github.com/open-webui/open-webui), the free chat app that runs local models or ChatGPT, Claude, Gemini and Mistral.

## Install

1. In Open WebUI: **Workspace → Tools → +**. Paste the content of [`obsidian_tool.py`](obsidian_tool.py), save.
2. Click the tool's gear icon and set **vault_path** to your vault folder.
3. In a chat, turn the **Obsidian** tool on. Done.

## Why you'll like it

- **Just ask.** Write, add to, read or find notes in plain words.
- **Safe by design.** Locked to your vault, hidden folders off limits, a read-only switch if you want it.
- **Any model.** Local and free with Ollama, or your favorite cloud AI.

## More

[Full guide](docs/GUIDE.md): Docker setup, settings, Claude Desktop, tests.

MIT license.

[Version française](README.fr.md)
