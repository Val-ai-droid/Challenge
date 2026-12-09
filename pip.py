from pathlib import Path
Path("requirements.txt").write_text("requests==2.32.3\nflask==3.1.0\n", encoding="utf-8")
for line in Path("requirements.txt").read_text(encoding="utf-8").splitlines():
    name, version = line.split("==")
    print(f"{name:<10} version {version}")

try:
    import magic_cats
except ModuleNotFoundError as e:
    print("Error:", e)
    print("Install it using a command: pip install magic_cats") 
           
