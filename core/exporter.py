from pathlib import Path
from datetime import datetime, timezone
import re

def _safe_name(value):
    value = re.sub(r"[^A-Za-z0-9_.-]+", "_", str(value)).strip("._")
    return value[:90] or "result"

def export_txt(name, heading, data, config):
    out = Path(config["paths"]["results"])
    out.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().astimezone().strftime("%Y%m%d_%H%M%S") if config["export"].get("include_timestamp", True) else ""
    filename = _safe_name(name) + (f"_{stamp}" if stamp else "") + ".txt"
    path = out / filename
    lines = ["=" * 64, f" {heading}", "=" * 64]
    if isinstance(data, dict):
        for key, value in data.items():
            lines.append(f"{str(key).upper():24}: {value}")
    elif isinstance(data, list):
        for item in data:
            lines.append(str(item))
    else:
        lines.append(str(data))
    lines.extend(["=" * 64, "Generated locally by Database Tools.", ""])
    path.write_text("\n".join(lines), encoding="utf-8")
    try:
        path.chmod(0o600)
    except OSError:
        pass
    return str(path)
