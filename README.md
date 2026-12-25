Here is a clean, minimal upgrade that keeps your exact content—no extra sections or fluff, just proper Markdown formatting and valid TOML:

```markdown
### How to add an MCP server to any host (Codex, Claude, etc.)

1. **Open your terminal.**
2. **Open the config file:**
   ```bash
   open ~/.codex/config.toml

```

3. **Add this at the end of the file:**
```toml
[mcp_servers.your_server_name]
command = "python3"
args = ["/absolute/path/to/your_server.py"]
enabled = true

```



