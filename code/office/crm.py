# crm.py - a whole CRM for a builder, in one file. Run it, then open http://localhost:8010
# Everything it needs comes with Python. Your data stays in crm.db, on your computer.
import json, sqlite3, sys
from datetime import date, timedelta
from html import escape as safe                             # never put typed words on a page without this
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs

STAGES = {"Heard about it": 0.05, "Bidding": 0.20, "Shortlist": 0.50, "Won": 1.0, "Lost": 0.0}     # my odds. Use yours
KINDS = ["Owner", "Architect", "Subcontractor", "Supplier", "Inspector", "Neighbor"]

db = sqlite3.connect(sys.argv[1] if len(sys.argv) > 1 else "crm.db", check_same_thread=False, isolation_level=None)
db.row_factory = sqlite3.Row
db.executescript("""
PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS companies (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE, kind TEXT, person TEXT, phone TEXT);
CREATE TABLE IF NOT EXISTS deals (id INTEGER PRIMARY KEY, company INTEGER NOT NULL REFERENCES companies, name TEXT NOT NULL,
  value REAL NOT NULL DEFAULT 0, stage TEXT NOT NULL, next_step TEXT, due TEXT);
CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, company INTEGER NOT NULL REFERENCES companies, day TEXT, words TEXT);
""")
ask = lambda sql, *blanks: db.execute(sql, blanks).fetchall()           # the ? marks keep typed words out of the SQL

STYLE = """<meta name=viewport content="width=device-width"><style>body{font:17px/1.5 system-ui;max-width:900px;margin:24px auto;padding:0 16px}
table{border-collapse:collapse;display:block;overflow-x:auto}td,th{border-bottom:1px solid #ccc;padding:8px;text-align:left}.late{color:#b3261e;font-weight:700}
form{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0}input,select,button{font:inherit;padding:8px}</style>"""
def pick(name, options, chosen=""):
    return f"<select name={name} aria-label={name}>" + "".join(f"<option{' selected' if o == chosen else ''}>{safe(o)}</option>" for o in options) + "</select>"
def box(name, hint, kind="text", value=""):
    return f'<input name={name} type={kind} aria-label="{hint}" placeholder="{hint}" value="{safe(str(value or ""))}">'

def home():
    rows = ask("SELECT d.*, c.name AS who FROM deals d JOIN companies c ON c.id = d.company ORDER BY stage IN ('Won','Lost'), due")
    likely = sum(r["value"] * STAGES[r["stage"]] for r in rows)
    page = f"<h1>Work we're chasing</h1><p>Likely work, after the odds: <b>${likely:,.0f}</b></p><table><tr><th>Job<th>Who<th>Value<th>Stage<th>Next step<th>Due</tr>"
    for r in rows:
        late = r["due"] and r["due"] < str(date.today()) and r["stage"] not in ("Won", "Lost")
        page += f"""<tr><td>{safe(r['name'])}<td><a href="/company/{r['company']}">{safe(r['who'])}</a><td>${r['value']:,.0f}
          <td><form method=post action="/move/{r['id']}">{pick('stage', STAGES, r['stage'])}<button>Save</button></form>
          <td>{safe(r['next_step'] or '')}<td class="{'late' if late else ''}">{safe(r['due'] or '')}{' LATE' if late else ''}</tr>"""
    page += "</table><h2>Companies</h2><p>" + ", ".join(f'<a href="/company/{c["id"]}">{safe(c["name"])}</a>' for c in ask("SELECT * FROM companies ORDER BY name")) + "</p>"
    return page + f"<form method=post action=/company>{box('name', 'New company')}{pick('kind', KINDS)}{box('person', 'Person')}{box('phone', 'Phone')}<button>Add</button></form>"

def company(id):
    c = ask("SELECT * FROM companies WHERE id = ?", id)[0]
    page = f"<p><a href=/>Back</a></p><h1>{safe(c['name'])}</h1><p>{safe(c['kind'] or '')}. {safe(c['person'] or '')} {safe(c['phone'] or '')}</p><h2>What we've talked about</h2>"
    page += "".join(f"<p><b>{n['day']}</b> {safe(n['words'])}</p>" for n in ask("SELECT * FROM notes WHERE company = ? ORDER BY id DESC", id))
    page += f"<form method=post action=/note/{id}>{box('words', 'What happened?')}<button>Add note</button></form><h2>New job</h2>"
    return page + f"""<form method=post action=/deal/{id}>{box('name', 'Job')}{box('value', 'Value in dollars', 'number')}{pick('stage', STAGES)}
      {box('next_step', 'Next step')}{box('due', 'Due', 'date', date.today() + timedelta(days=7))}<button>Add job</button></form>"""

class Desk(BaseHTTPRequestHandler):
    def send(self, body, kind="text/html", code=200):
        self.send_response(code); self.send_header("Content-Type", kind + "; charset=utf-8"); self.end_headers()
        self.wfile.write((STYLE + body if kind == "text/html" else body).encode())
    def do_GET(self):
        path = self.path.strip("/").split("/")
        if self.headers.get("Host") not in ("localhost:8010", "127.0.0.1:8010"): return self.send("No", code=403)
        try:
            if path == [""]: self.send(home())
            elif path[0] == "company": self.send(company(int(path[1])))
            elif path == ["api", "deals"]: self.send(json.dumps([dict(r) for r in ask("SELECT * FROM deals")]), "application/json")
            else: self.send("Not here", code=404)
        except (IndexError, ValueError): self.send("Not here", code=404)
    def do_POST(self):
        if self.headers.get("Origin") not in ("http://localhost:8010", "http://127.0.0.1:8010"):    # only take orders from our own pages
            return self.send("No", code=403)
        typed = {k: v[0].strip() for k, v in parse_qs(self.rfile.read(int(self.headers["Content-Length"])).decode()).items()}
        what, *id = self.path.strip("/").split("/")
        get, back = typed.get, "/"
        try:
            if what == "company": db.execute("INSERT INTO companies (name, kind, person, phone) VALUES (?,?,?,?)", (typed["name"], get("kind"), get("person"), get("phone")))
            elif what == "note": db.execute("INSERT INTO notes (company, day, words) VALUES (?,?,?)", (id[0], str(date.today()), typed["words"])); back = f"/company/{int(id[0])}"
            elif what == "move" and get("stage") in STAGES: db.execute("UPDATE deals SET stage = ? WHERE id = ?", (get("stage"), id[0]))
            elif what == "deal" and get("stage") in STAGES: db.execute("INSERT INTO deals (company, name, value, stage, next_step, due) VALUES (?,?,?,?,?,?)",
                                                                       (id[0], typed["name"], float(get("value", 0)), get("stage"), get("next_step"), get("due")))
        except (KeyError, IndexError, ValueError, sqlite3.IntegrityError): return self.send("Something's missing, or it's already there. Go back and check.", code=400)
        self.send_response(303); self.send_header("Location", back); self.end_headers()
    def log_message(self, *a): pass

if __name__ == "__main__":
    print("Open http://localhost:8010 in your browser. Press Ctrl+C here to stop.")
    ThreadingHTTPServer(("127.0.0.1", 8010), Desk).serve_forever()       # this computer only. It has no login
