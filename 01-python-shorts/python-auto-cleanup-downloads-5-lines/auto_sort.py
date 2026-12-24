from pathlib import Path


def organize_folder(target: Path, dry_run: bool = True) -> dict[str, int]:
    moved: dict[str, int] = {}
    for item in target.iterdir():
        if item.is_file():
            ext_dir = item.suffix[1:].upper() or "MISC"
            moved[ext_dir] = moved.get(ext_dir, 0) + 1
            if not dry_run:
                dest = target / ext_dir
                dest.mkdir(exist_ok=True)
                item.rename(dest / item.name)
    return moved


if __name__ == "__main__":
    print("Preview summary on current folder:", organize_folder(Path("."), dry_run=True))
