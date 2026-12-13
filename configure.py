"""Write client snippets locally without changing a user's global settings."""
from pathlib import Path
import sys,json
folder=Path(__file__).resolve().parent
settings={'command':sys.executable,'args':[str(folder/'server.py')]}
(folder/'mcp.json').write_text(json.dumps({'mcpServers':{'hverge':settings}},indent=2,ensure_ascii=False),encoding='utf8')
(folder/'codex-mcp.toml').write_text('[mcp_servers.hverge]\n'+''.join(k+' = '+json.dumps(v,ensure_ascii=False)+'\n' for k,v in settings.items()),encoding='utf8')
print('Created mcp.json and codex-mcp.toml in',folder)
