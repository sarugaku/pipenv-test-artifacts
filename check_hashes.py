"""Verify SHA-256 sidecars for distributions in the offline index."""

import hashlib
import sys
from pathlib import Path


def main() -> int:
    root = Path(__file__).resolve().parent
    errors = []
    checked = 0
    for directory in sorted(root.iterdir()):
        if not directory.is_dir() or directory.name.startswith(".") or directory.name == "fixtures":
            continue
        files = {path for path in directory.iterdir() if path.is_file()}
        for path in sorted(files):
            if path.suffix == ".sha256":
                if path.with_suffix("") not in files:
                    errors.append(f"Missing artifact for {path.relative_to(root)}")
                continue
            sidecar = path.with_name(path.name + ".sha256")
            if sidecar not in files:
                errors.append(f"Missing checksum for {path.relative_to(root)}")
                continue
            with path.open("rb") as artifact:
                actual = hashlib.file_digest(artifact, "sha256").hexdigest()
            if sidecar.read_text(encoding="ascii").strip() != actual:
                errors.append(f"Checksum mismatch for {path.relative_to(root)}")
            checked += 1

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Verified {checked} artifact checksums.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
