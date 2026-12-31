#!/bin/sh
# start.sh - run Massing's engine on your own computer, for you and your AI. Run it beside the massing folder
HERE=$(pwd); mkdir -p "$HERE/massing-data/ifc" "$HERE/massing-data/files"
export PYTHONPATH="$HERE/massing/services/api/src:$HERE/massing/services/data/src"
export DATABASE_URL="sqlite:///$HERE/massing-data/massing.db" IFC_DIR="$HERE/massing-data/ifc" STORAGE_DIR="$HERE/massing-data/files"
cat > .mcp.json <<J
{"mcpServers": {"massing": {"command": "$HERE/massing-env/bin/python", "args": ["$HERE/massing/services/api/mcp_server.py"],
  "env": {"PYTHONPATH": "$PYTHONPATH", "DATABASE_URL": "$DATABASE_URL", "IFC_DIR": "$IFC_DIR", "STORAGE_DIR": "$STORAGE_DIR"}}}}
J
echo "Massing is at http://127.0.0.1:8000/docs. Your AI's settings are in .mcp.json. Press Ctrl+C to stop."
"$HERE/massing-env/bin/python" -m uvicorn aec_api.main:app --host 127.0.0.1 --port 8000
