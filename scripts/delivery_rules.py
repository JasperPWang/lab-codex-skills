"""Install or verify just the managed delivery section of the Codex instructions."""
import argparse
from codecs import BOM_UTF8
import os
from pathlib import Path
import stat
import tempfile

BEGIN = b"<!-- lab-delivery:begin -->"
END = b"<!-- lab-delivery:end -->"
ROOT = Path(__file__).resolve().parents[1]
REF = Path("personal-design-taste/references")


def merge(old, block):
    if old.startswith(BOM_UTF8):
        return BOM_UTF8 + merge(old[len(BOM_UTF8):], block)
    old.decode("utf-8")
    block.decode("utf-8")
    if not (block.startswith(BEGIN + b"\n") and block.endswith(b"\n" + END)
            and block.count(BEGIN) == block.count(END) == 1):
        raise ValueError("Invalid delivery block")
    if BEGIN not in old and END not in old:
        separator = b"\n" if old.endswith(b"\n") else b"\n\n"
        return old + (separator if old else b"") + block + b"\n"
    if old.count(BEGIN) != 1 or old.count(END) != 1:
        raise ValueError("Incomplete or duplicate delivery markers")
    start, stop = old.index(BEGIN), old.index(END) + len(END)
    if (start + len(BEGIN) >= stop - len(END)
            or (start and old[start - 1:start] != b"\n")
            or not old[start + len(BEGIN):].startswith((b"\n", b"\r\n"))
            or old[stop - len(END) - 1:stop - len(END)] != b"\n"
            or (stop != len(old) and not old[stop:].startswith((b"\n", b"\r\n")))):
        raise ValueError("Invalid marker boundaries")
    return old[:start] + block + old[stop:]


def install(folder, block, apply=False):
    target = folder / "AGENTS.md"
    override = folder / "AGENTS.override.md"
    if override.is_symlink() or override.exists():
        raise ValueError("Global AGENTS.override.md may shadow the managed instructions")
    if target.is_symlink():
        raise ValueError("Refusing to replace a symlink")
    exists = target.exists()
    mode = 0o600
    if exists:
        meta = target.stat()
        if not stat.S_ISREG(meta.st_mode) or meta.st_nlink != 1 or meta.st_uid != os.getuid():
            raise ValueError("Expected an owned, regular, unshared instructions file")
        mode = stat.S_IMODE(meta.st_mode) & 0o777
    old = target.read_bytes() if exists else b""
    new = merge(old, block)
    if merge(new, block) != new:
        raise ValueError("Managed section did not round-trip")
    if new == old:
        return
    if not apply:
        raise ValueError("Delivery section missing or outdated")
    with tempfile.NamedTemporaryFile(dir=folder, delete=False) as stage:
        temp = Path(stage.name)
        try:
            stage.write(new)
            stage.flush()
            os.fchmod(stage.fileno(), mode)
            os.fsync(stage.fileno())
            if target.is_symlink() or target.exists() != exists:
                raise ValueError("Instructions changed concurrently")
            if exists:
                current = target.stat()
                if not os.path.samestat(meta, current) or meta.st_ctime_ns != current.st_ctime_ns or target.read_bytes() != old:
                    raise ValueError("Instructions changed concurrently")
                os.replace(temp, target)
            else:
                os.link(temp, target)
        finally:
            temp.unlink(missing_ok=True)
    if target.lstat().st_nlink != 1 or target.read_bytes() != new:
        raise ValueError("Read-back mismatch")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--apply", action="store_true", help="Update only the managed block; default is check-only")
    args = cli.parse_args()
    home = Path.home() / ".codex"
    try:
        for name in ("delivery.md", "global-delivery.md"):
            if not (home / "skills" / REF / name).samefile(ROOT / REF / name):
                raise ValueError("Codex does not load the expected delivery rules")
        install(home, (ROOT / REF / "global-delivery.md").read_bytes().rstrip(b"\n"), args.apply)
    except (OSError, ValueError) as error:
        cli.error(str(error))
    print("Codex delivery instructions verified")
