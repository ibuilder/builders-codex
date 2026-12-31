# report_issue.py - send a problem, not the whole building. Writes a BCF file any coordination program can open
import datetime, math, pathlib, re, uuid, zipfile
from xml.sax.saxutils import escape
here = pathlib.Path(__file__).parent
text = (here / "room.ifc").read_text()                                             # run make_room.py first
def find(name): return re.search(rf"\('([^']{{22}})',[^,]*,'{re.escape(name)}'", text)[1]   # a part's permanent ID

title = "Three sprinkler heads can't reach the east wall"
note = "Heads 4, 8 and 12 are 9 feet from the wall. The most is 7.5. The wall moved and the heads didn't. Who's on it?"
parts = [find(n) for n in ("Head 4", "Head 8", "Head 12")]
eye, look = (6.0, 5.5, 2.0), (12.0, 5.5, 3.0)                                      # meters: where to stand, what to look at
far = math.dist(eye, look); way = [(b - a) / far for a, b in zip(eye, look)]
up = [-way[0] * way[2], -way[1] * way[2], 1 - way[2] ** 2]; long = math.hypot(*up); up = [u / long for u in up]
def xyz(tag, p): return f"<{tag}>" + "".join(f"<{a}>{v:.6f}</{a}>" for a, v in zip("XYZ", p)) + f"</{tag}>"

topic, view, comment = (str(uuid.uuid4()) for _ in range(3))
now, me = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "super@example.com"
markup = f"""<?xml version="1.0" encoding="UTF-8"?>
<Markup><Topic Guid="{topic}" TopicType="Clash" TopicStatus="Open"><Title>{escape(title)}</Title>
<CreationDate>{now}</CreationDate><CreationAuthor>{me}</CreationAuthor></Topic>
<Comment Guid="{comment}"><Date>{now}</Date><Author>{me}</Author><Comment>{escape(note)}</Comment>
<Viewpoint Guid="{view}"/></Comment>
<Viewpoints Guid="{view}"><Viewpoint>viewpoint.bcfv</Viewpoint></Viewpoints></Markup>"""
picked = "".join(f'<Component IfcGuid="{p}"/>' for p in parts)
viewpoint = f"""<?xml version="1.0" encoding="UTF-8"?>
<VisualizationInfo Guid="{view}"><Components><Selection>{picked}</Selection><Visibility DefaultVisibility="true"/></Components>
<PerspectiveCamera>{xyz("CameraViewPoint", eye)}{xyz("CameraDirection", way)}{xyz("CameraUpVector", up)}
<FieldOfView>60</FieldOfView></PerspectiveCamera></VisualizationInfo>"""
version = '<?xml version="1.0" encoding="UTF-8"?>\n<Version VersionId="2.1"><DetailedVersion>2.1</DetailedVersion></Version>'
with zipfile.ZipFile(here / "heads.bcfzip", "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("bcf.version", version)
    z.writestr(f"{topic}/markup.bcf", markup)
    z.writestr(f"{topic}/viewpoint.bcfv", viewpoint)
print(f"{title}\n  points at {len(parts)} parts. heads.bcfzip is {(here / 'heads.bcfzip').stat().st_size:,} bytes")
print(f"  The building it talks about is {(here / 'room.ifc').stat().st_size / 1024:.0f} kilobytes, and stayed home")
