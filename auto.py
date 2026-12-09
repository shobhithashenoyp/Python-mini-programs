from pathlib import Path
import shutil

folder = Path("C:/Users/HP/Desktop/Auto Folder")

for file in list(folder.iterdir()):
    if file.is_file():
        ext = file.suffix[1:].lower() or "others"
        target = folder / ext
        target.mkdir(exist_ok=True)
        shutil.move(str(file), str())
        print(f"Moved {file.name} to {ext}/")