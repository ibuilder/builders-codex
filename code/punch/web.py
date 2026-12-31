# web.py - the finishes: the part people touch.   pip install flask, then: python web.py
from flask import Flask, redirect, render_template_string, request
import punch
app = Flask(__name__)
PAGE = """<!doctype html><html lang="en"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Punch list</title>
<style>body{font:18px/1.4 system-ui;margin:0 auto;max-width:34rem;padding:1rem;color:#1d2b36}input,button{font:inherit;width:100%;
padding:.7rem;margin:.2rem 0 .6rem;box-sizing:border-box;border:1px solid #53616b;border-radius:6px}button{background:#2f5d7c;color:#fff}
article{border-left:6px solid #c2452d;background:#f5f2ea;padding:.6rem .8rem;margin:.8rem 0}.ready{border-color:#c8892f}.no{color:#a32f1a}</style>
<h1>Punch list</h1>{% if no %}<p class="no" role="alert"><b>{{ no }}</b></p>{% endif %}
<p>{% for t in left %}<b>{{ t.trade }}</b>: {{ t.open }} open, {{ t.ready }} to check. {% else %}Nothing left. Go home.{% endfor %}</p>
{% for i in items %}<article class="{{ i.state }}"><b>{{ i.room }}, {{ i.trade }}</b><br>{{ i.what }}
<form method="post" action="/move/{{ i.id }}"><label>Your name<input name="who" required></label>
{% for did in moves[i.state] %}<button name="did" value="{{ did }}">{{ did.capitalize() }}</button>{% endfor %}</form></article>{% endfor %}
<h2>Add one</h2><form method="post" action="/add">{% for f, l in fields %}<label>{{ l }}<input name="{{ f }}" required></label>{% endfor %}
<button>Add it</button></form></html>"""
FIELDS = [("room", "Room"), ("trade", "Trade"), ("what", "What's wrong"), ("who", "Your name")]

def page(no="", code=200):
    db = punch.connect()
    items = db.execute("SELECT * FROM item WHERE state != 'closed' ORDER BY state DESC, room").fetchall()
    moves = {s: [d for (at, d) in punch.MOVES if at == s] for s in ("open", "ready")}
    return render_template_string(PAGE, items=items, left=punch.left(db), moves=moves, fields=FIELDS, no=no), code

@app.get("/")
def home(): return page()

@app.post("/add")
def add():
    try: punch.add(punch.connect(), *(request.form.get(f, "") for f, _ in FIELDS))
    except ValueError as no: return page(str(no), 400)
    return redirect("/", 303)

@app.post("/move/<int:n>")
def move(n):
    try: punch.move(punch.connect(), n, request.form.get("did", ""), request.form.get("who", ""))
    except ValueError as no: return page(str(no), 400)
    return redirect("/", 303)

if __name__ == "__main__":
    app.run(port=5000)                             # this computer only, until it has logins
