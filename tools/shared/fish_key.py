"""Fish Audio API key loader (template).

Reads FISH_API_KEY from the process environment only. It never prints, logs, returns or writes the key.
If your platform keeps the key somewhere else (a secret file, a secret manager), load it into the environment
of this process before importing fishlib, and never write it to a shared file.

Usage:
    from fish_key import load_fish_key
    load_fish_key()          # raises if FISH_API_KEY is missing
"""
import os


def load_fish_key() -> None:
    value = os.environ.get("FISH_API_KEY", "").strip()
    if not value:
        raise RuntimeError("FISH_API_KEY is not set in the environment. Set it for this process only; never write it to a file.")
    os.environ["FISH_API_KEY"] = value


if __name__ == "__main__":
    try:
        load_fish_key()
        print("FISH_API_KEY set: True")
    except RuntimeError as e:
        print("FISH_API_KEY set: False:", e)
