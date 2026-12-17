"""Build the optional derived transport bytes of one authored module."""
import argparse
import hashlib
import struct
import os
from pathlib import Path
import tempfile

EXTENSIONS = frozenset((".phclass", ".phability", ".pheffect", ".phnpc", ".phbeh", ".phenc", ".phmap"))
ROOT = Path(__file__).resolve().parents[1]


def check_media(path):
    """Keep prepared images separate from module.pack and check their transport identity.

    The application validator owns declarations, exact sizes, PNG decoding and
    cross-module references. This tool never interprets the manifest language.
    """
    media = path / "media"
    if not media.exists():
        return
    if media.is_symlink() or media.is_junction() or not media.is_dir():
        raise ValueError("Expected an ordinary media directory")
    for image in media.iterdir():
        if image.is_symlink() or image.is_junction() or not image.is_file():
            raise ValueError("Expected a direct media file")
        with image.open("rb") as source:
            data = source.read(256 * 1024 + 1)
        if not 57 <= len(data) <= 256 * 1024 or image.name != hashlib.sha256(data).hexdigest() + ".png":
            raise ValueError("Expected a bounded PNG with its exact SHA-256 filename: " + image.name)
        if (not data.startswith(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR") or
                struct.unpack_from(">II", data, 16) not in ((64, 64), (256, 256)) or
                data[24:29] != bytes([8, 6, 0, 0, 0])):
            raise ValueError("Expected prepared RGBA8 media: " + image.name)


def build(relative, check):
    path = ROOT / relative
    if Path(relative).is_absolute() or ".." in Path(relative).parts or not path.is_dir() or path == ROOT:
        raise ValueError("Choose one repository-relative module directory")
    for parent in (path, *path.parents):
        if parent == ROOT: break
        if parent.is_symlink() or parent.is_junction(): raise ValueError("Linked directory")
    files = []
    pending = [path]
    while pending:
        folder = pending.pop()
        rows = list(folder.iterdir())
        if any(p.is_symlink() or p.is_junction() for p in rows): raise ValueError("Linked module entry")
        manifests = [p for p in rows if p.suffix.lower() == ".phpkg"]
        if folder != path and manifests: continue
        if folder == path and len(manifests) != 1: raise ValueError("Choose one module with one manifest")
        for item in rows:
            if item.is_dir(): pending.append(item)
            elif item.is_file() and item.suffix in EXTENSIONS: files.append(item)
            elif item.suffix.lower().startswith(".ph") and item.suffix != ".phpkg":
                raise ValueError("Unknown authored extension " + item.name)
    check_media(path)
    if not 1 <= len(files) <= 255: raise ValueError("Expected 1 to 255 definitions")
    data = bytearray()
    for file in sorted(files, key=lambda f: f.relative_to(path).as_posix().encode("utf-16-be")):
        with file.open("rb") as stream:
            chunk = stream.read(256 * 1024 - len(data) + 1)
        if not chunk or len(data) + len(chunk) > 256 * 1024: raise ValueError("Empty source or pack exceeds 256 KiB")
        data.extend(chunk)
    target = path / "module.pack"
    if check:
        if not target.is_file() or target.stat().st_size != len(data) or target.read_bytes() != data:
            raise ValueError("Missing or stale pack in " + str(path))
    else:
        with tempfile.TemporaryDirectory(dir=path) as temp:
            pending_file = Path(temp) / "module.pack"
            pending_file.write_bytes(data)
            os.replace(pending_file, target)
    print(f"{relative}  {len(files)} definitions  {len(data)} bytes")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("module", nargs="+")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for module in args.module: build(module, args.check)
