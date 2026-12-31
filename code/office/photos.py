# photos.py - put a folder of phone pictures into one folder per day. It copies. It never deletes
import pathlib, shutil, sys
from datetime import datetime
source, target = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
count = 0
for picture in sorted(source.iterdir()):
    if picture.suffix.lower() not in {".jpg", ".jpeg", ".png", ".heic"}:
        continue
    taken = datetime.fromtimestamp(picture.stat().st_mtime)          # when the file was last saved
    folder = target / f"{taken:%Y-%m-%d}"
    folder.mkdir(parents=True, exist_ok=True)
    copy = folder / f"{taken:%H%M%S}_{picture.name}"
    if not copy.exists():
        shutil.copy2(picture, copy)
        count += 1
print(f"Filed {count} pictures into {target}")
