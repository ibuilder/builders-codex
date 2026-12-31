# page_check.py - can everybody use this web page? A first look, not a certificate
from html.parser import HTMLParser
PAGE = '''<html><img src="site.jpg"><img src="logo.png" alt="Codex Builders">
<input id="name"><label for="email">Email</label><input id="email"><a href="plan.pdf">click here</a></html>'''
class Check(HTMLParser):
    def __init__(self):
        super().__init__(); self.labels, self.inputs, self.bad, self.link = set(), [], [], False
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html" and "lang" not in a: self.bad.append("Page doesn't say what language it's in")
        if tag == "img" and "alt" not in a: self.bad.append(f"{a.get('src')}: no words for someone who can't see it")
        if tag == "label": self.labels.add(a.get("for"))
        if tag == "input": self.inputs.append(a.get("id"))
        self.link = tag == "a"
    def handle_data(self, text):
        if self.link and text.lower() in ("click here", "more", "here"): self.bad.append(f"Link says '{text}'. To what?")
def light(color):                               # how bright the eye sees it, from the WCAG formula
    parts = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in parts]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b
def contrast(a, b):
    hi, lo = sorted((light(a), light(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)
c = Check(); c.feed(PAGE)
c.bad += [f"Box '{i}' has no label" for i in c.inputs if i not in c.labels]
print("\n".join(c.bad))
for name, ink, paper in (("Gray on white", "#999999", "#ffffff"), ("Our blue on white", "#2f5d7c", "#ffffff")):
    r = contrast(ink, paper)
    print(f"{name}: {r:.1f} to 1, {'fine' if r >= 4.5 else 'too faint, needs 4.5'}")
