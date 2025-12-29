# MCP Installation Guide for Claude Desktop

This project includes a Model Context Protocol (MCP) server that allows Claude Desktop to use your **Language Assistant** model.

## Prerequisites
1.  **Python 3.10+** installed.
2.  **Claude Desktop** app installed.
3.  The backend server must be running (`python3 backend/main.py`).

## Installation Steps

1.  **Install Requirements**:
    ```bash
    pip install -r mcp/requirements.txt
    ```

2.  **Configure Claude Desktop**:
    - Edit config file:
        - macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`
        - Windows: `%APPDATA%\Claude\claude_desktop_config.json`
    
    - Add/Update:
    ```json
    {
      "mcpServers": {
        "lang-bot": {
          "command": "python3",
          "args": [
            "/Users/msemihoner/Desktop/mis453-midterm/mcp/server.py"
          ]
        }
      }
    }
    ```

3.  **Restart Claude**:
    - Ask: *"Translate this using my local tool: Hello world"*
