# MCP SMS Gateway

This project implements an MCP (Model Context Protocol) server that manages an SMS list stored in a GitHub CSV file.

With that, your agent can send SMS messages through this MCP server to any phone number. One day if you see a SMS message from your cell phone, it might be come from here. 

![Agentic SMS](./images/agent2sms.png)

### Cursor Integration

**Option 1: UI Configuration**

1.  Go to **Settings** > **Features** > **MCP**.
2.  Add a new server:
    - **Name**: `sms-gateway`
    - **Type**: `command`
    - **Name**: `sms-gateway`
    - **Type**: `command`
    - **Command**: `uv`
    - **Args**: `run --with /absolute/path/to/dist/mcp_my_sms_gateway-0.0.1.whl mcp-sms-gateway-server`
      *(Note: Use absolute path to the `.whl` file)*
    - **Env**: Add `SMS_GATEWAY_FILE_URL` and `GITHUB_TOKEN`.

**Option 2: mcp.json**

You can also use a configuration file. Create a file (e.g. `mcp.json` in your project root or at `~/.cursor/mcp.json`) with the following content:

```json
{
  "mcpServers": {
    "sms-gateway": {
      "command": "uv",
      "args": [
        "run",
        "--with",
        "/absolute/path/to/dist/mcp_my_sms_gateway-0.0.1.whl",
        "mcp-sms-gateway-server"
      ],
      "env": {
        "SMS_GATEWAY_FILE_URL": "...",
        "GITHUB_TOKEN": "..."
      }
    }
  }
}
```

See `mcp.json` in this repo for a copy-pasteable example.

Example with Cursor:
![example with cursor](./images/cursor-example.png)

