import json
from pathlib import Path

def load_config(path):
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"Config file not found: {p}")
    cfg = json.loads(p.read_text(encoding="utf-8"))
    for key in ("paths", "export", "privacy"):
        if key not in cfg:
            raise ValueError(f"Missing config section: {key}")
    return cfg
