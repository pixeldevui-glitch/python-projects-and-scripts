"""Read-only folder size inspector (Python 3.12 stdlib)."""
from pathlib import Path
import sys

def dir_size_bytes(path: Path) -> int:
    total = 0
    try:
        for entry in path.rglob("*"):
            if entry.is_file():
                total += entry.stat().st_size
    except PermissionError:
        pass
    return total

def scan_top_folders(root: Path, limit: int = 8):
    rows = []
    for child in root.iterdir():
        size = dir_size_bytes(child) if child.is_dir() else child.stat().st_size
        rows.append((child.name, size))
    rows.sort(key=lambda x: x[1], reverse=True)
    return rows[:limit]

if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    for name, sz in scan_top_folders(target):
        print(f"{name:28s} {sz / (1024*1024):8.2f} MB")
