import tempfile
from pathlib import Path
from disk_map import scan_top_folders

with tempfile.TemporaryDirectory() as td:
    p = Path(td)
    (p / "big_folder").mkdir()
    (p / "big_folder" / "a.bin").write_bytes(b"x" * 4096)
    (p / "small.txt").write_bytes(b"hi")
    res = scan_top_folders(p)
    assert res[0][0] == "big_folder" and res[0][1] == 4096
    print("PASS: Read-only disk inspector sorted folders accurately:", res)
