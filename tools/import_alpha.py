"""Import verified original alpha ZIP into the repository."""
import hashlib
from pathlib import Path, PurePosixPath
import sys
import zipfile

EXPECTED = "a2e9c5cf20a5a18ac88bd05f224880d64b3aec73fd9968271985ffa2a48d272a"
ROOT = Path(__file__).resolve().parents[1]

def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 tools/import_alpha.py ARCHIVE.zip")
    source = Path(sys.argv[1])
    if hashlib.sha256(source.read_bytes()).hexdigest() != EXPECTED:
        raise SystemExit("SHA-256 mismatch; use the original alpha archive.")
    with zipfile.ZipFile(source) as archive:
        entries = [item for item in archive.infolist() if not item.is_dir()]
        if len(entries) != 120:
            raise SystemExit("Unexpected file count")
        for item in entries:
            path = PurePosixPath(item.filename)
            target = ROOT.joinpath(*path.parts)
            if path.is_absolute() or ".." in path.parts or "\\" in item.filename or not target.resolve().is_relative_to(ROOT):
                raise SystemExit(f"Unsafe path: {item.filename}")
        for item in entries:
            target = ROOT / item.filename
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(archive.read(item))
        print(f"Imported {len(entries)} original files.")

if __name__ == "__main__":
    main()
