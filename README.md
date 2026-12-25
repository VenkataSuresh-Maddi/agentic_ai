how to add the mcp to the any host(codex,claude,...)
1.open terminal 
2.run this prompt open ~/.codex/config.toml
3.add the text at the end 
[mcp_servers.your_server_name]
command = "execution command(python execution command)"
args = [absolute path of the server]
enabled = true
