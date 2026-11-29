from pathlib import Path

def ensure_private_paths(config):
    for key in ("database", "results", "logs"):
        p = Path(config["paths"][key])
        p.parent.mkdir(parents=True, exist_ok=True)
        if key != "database":
            p.mkdir(parents=True, exist_ok=True)
        try:
            p.chmod(0o700 if p.is_dir() else 0o600)
        except OSError:
            pass
