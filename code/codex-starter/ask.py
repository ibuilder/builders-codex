# ask.py - use the job commands with a free AI on your own computer. Nothing leaves it.
#   python ask.py daily sample-job/notes.txt
#   python ask.py rfi "Two sleeves on floor 2 don't line up with S-201 near C4"
import json, os, re, sys, urllib.error, urllib.request
from pathlib import Path

HERE = Path(__file__).parent
MODEL = os.environ.get("CODEX_MODEL", "qwen3.5:9b")
ROOM = 16_384                                 # tokens it can hold at once, about 12,000 words

def build(command, things):
    """Site rules + the command + whatever files or words you gave it."""
    recipe = HERE / ".opencode" / "commands" / f"{command}.md"
    if not recipe.exists():
        names = ", ".join(sorted(f.stem for f in recipe.parent.glob("*.md")))
        sys.exit(f"No command called {command}. Try one of these: {names}")
    text = re.sub(r"^---.*?---\s*", "", recipe.read_text(encoding="utf-8"), flags=re.S)
    parts = []
    for thing in things:
        file = Path(thing)
        parts.append(f"--- FILE {file.name} ---\n{file.read_text(encoding='utf-8')}" if file.is_file() else thing)
    return (HERE / "AGENTS.md").read_text(encoding="utf-8"), text.replace("$ARGUMENTS", "\n\n" + "\n\n".join(parts))

def ask(rules, request):
    if len(rules + request) / 4 > ROOM * 0.75:     # about four letters to a token
        sys.exit("That's too long to read in one sitting. Give it one section at a time.")
    body = {"model": MODEL, "stream": False, "options": {"num_ctx": ROOM, "temperature": 0.2},
            "messages": [{"role": "system", "content": rules}, {"role": "user", "content": request}]}
    call = urllib.request.Request("http://localhost:11434/api/chat", json.dumps(body).encode(),
                                  {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(call, timeout=1800) as reply:
            return json.load(reply)["message"]["content"]
    except urllib.error.HTTPError as problem:
        sys.exit(f"Ollama said no: {problem.read().decode()[:200]}\nDid you run: ollama pull {MODEL}")
    except urllib.error.URLError:
        sys.exit("Ollama isn't running. Open the Ollama app, or run: ollama serve")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit('Use it like this: python ask.py daily sample-job/notes.txt')
    print(ask(*build(sys.argv[1], sys.argv[2:])))
