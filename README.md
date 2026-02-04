# FlashcardIt: Anki MCP Server

An MCP server that allows your LLM to create Anki flashcards from your chats and lecture notes.

## Features
- **Instant Add:** Cards are added directly to your local Anki via AnkiConnect.
- **Auto-Sync:** Triggers AnkiWeb sync automatically.
- **Backup:** Logs all created cards to `flashcards.md` and (optionally) commits them to Git.

## Setup

1.  **Install AnkiConnect:**
    - Open Anki.
    - Go to **Tools** -> **Add-ons** -> **Get Add-ons**.
    - Code: `2055492159`.
    - Restart Anki.

2.  **Install Dependencies:**
    ```bash
    ./install.sh
    ```
    (Or manually: `python3 -m venv .venv && source .venv/bin/activate && pip install mcp requests`)

3.  **Configure GitHub Backup (Optional):**
    - Create a new repository on GitHub.
    - Run:
      ```bash
      git remote add origin <your-repo-url>
      git push -u origin master
      ```

## Usage

### Configure your MCP Client (e.g., Claude Desktop, Zed)

Add this to your MCP settings file:

```json
{
  "mcpServers": {
    "flashcardit": {
      "command": "/home/ruri/Desktop/flashcardit/.venv/bin/python",
      "args": ["/home/ruri/Desktop/flashcardit/server.py"]
    }
  }
}
```

### In Chat
Simply ask the LLM:
> "Here are my notes on Biology. Create flashcards for the key concepts."

or

> "Add a card for 'Mitochondria' -> 'Powerhouse of the cell' to the Biology deck."
