"""Runner entri bounty Strangers Build Log.

Tidak ada jaringan dan tidak ada kredensial di sini. Runner hanya
memvalidasi entry.txt lokal: dekode UTF-8 secara ketat, tolak teks
kosong atau yang seluruhnya whitespace, tolak teks lebih dari
seribu karakter, kemudian salin isinya apa adanya ke
/output/entry.txt. OUTPUT_DIR tersedia khusus untuk pengujian.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 1000


def load_entry(path):
    data = path.read_bytes()
    return data.decode("utf-8", errors="strict")


def check_entry(text):
    if len(text) == 0:
        raise ValueError("entry kosong")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry {len(text)} karakter, maksimum {MAX_CHARS}")
    if text.isspace():
        raise ValueError("entry hanya whitespace")


def main():
    source = Path(__file__).resolve().parent / "entry.txt"
    try:
        text = load_entry(source)
        check_entry(text)
    except FileNotFoundError:
        print("Strangers Build Log: entry.txt hilang", file=sys.stderr)
        return 1
    except UnicodeDecodeError as exc:
        print(f"Strangers Build Log: UTF-8 tidak sah: {exc}", file=sys.stderr)
        return 1
    except ValueError as exc:
        print(f"Strangers Build Log: {exc}", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    # Atomik lewat berkas antara di folder yang sama, sehingga
    # pembaca output hanya melihat versi lama atau versi utuh.
    partial = out_dir / ".entry.partial"
    partial.write_bytes(text.encode("utf-8"))
    os.chmod(partial, 0o644)
    partial.replace(out_file)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
