# The Builder's Codex: free AI starter kit

Rules, commands and skills for an AI assistant that runs on your own computer. No account, no subscription, and your files stay home.

1. Install Python and [Ollama](https://ollama.com/download).
2. Run `python check.py`. It tells you which model fits this computer.
3. Run `ollama pull` with that model's name.
4. Run `python ask.py daily sample-job/notes.txt`.

On a computer with less than 16 GB, tell ask.py to use the small model first.
Windows: `$env:CODEX_MODEL = "qwen3.5:4b"`. Mac or Linux: `export CODEX_MODEL=qwen3.5:4b`

| File | What it is |
| --- | --- |
| `AGENTS.md` | The site rules. Every tool here reads them. `CLAUDE.md` points to the same file |
| `.opencode/commands/`, `.claude/commands/` | Seven commands: daily, rfi, scope-gap, level, lookahead, explain, inspect |
| `.claude/skills/` | Four skills: our-way, level-bids, read-the-specs, look-ahead. OpenCode and Claude Code both read this folder |
| `opencode.json` | Settings for OpenCode with a model on your own computer. It asks before it edits or runs anything |
| `ask.py`, `check.py` | The simple way in, for small computers |
| `level_bids.py` | The bid program the level-bids skill uses |
| `sample-job/` | Made-up notes and scopes to practice on |

Free models make mistakes, and small ones make more. Check every number, name and date before it leaves your desk.
MIT license.
