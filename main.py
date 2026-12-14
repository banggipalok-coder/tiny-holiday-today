#!/usr/bin/env python3
"""Name a Tiny Holiday for Today - make.fun mini entry generator."""
import os
import sys
from pathlib import Path

ENTRY = "First-Sip Ceremony Day: Hold your first hot drink in both hands, take 3 slow breaths in 30 seconds, then sip like a toast to yourself."

def validate(text: str) -> list[str]:
    errors = []
    if len(text) > 140:
        errors.append(f"too long: {len(text)} > 140")
    if len(text) < 100:
        errors.append(f"too short for target band: {len(text)} < 100")
    if "\n" in text.strip():
        errors.append("must be one line")
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        errors.append("must be ASCII")
    if ":" not in text:
        errors.append("missing name/celebration separator ':'")
    else:
        name, _, celebration = text.partition(":")
        if len(name.strip().split()) < 2:
            errors.append("holiday name too short")
        if len(celebration.strip()) < 30:
            errors.append("celebration too vague/short")
    if not any(ch.isdigit() for ch in text):
        errors.append("must contain a specific number")
    verbs = ("spend", "make", "put", "write", "leave", "give", "take", "hold", "sip", "breathe", "brew", "water", "call")
    lower = text.lower()
    if not any(v in lower for v in verbs):
        errors.append("celebration needs a concrete action verb")
    return errors

def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    # local fallback anchored to this script, never cwd
    return Path(__file__).resolve().parent / "output"

def main() -> int:
    errors = validate(ENTRY)
    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="ascii")
    os.chmod(target, 0o644)
    # round-trip verify
    read_back = target.read_text(encoding="ascii").rstrip("\n")
    if read_back != ENTRY:
        print("FAIL: round-trip mismatch", file=sys.stderr)
        return 1
    print(f"OK {len(ENTRY)} chars: {ENTRY}")
    print(f"wrote {target}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
