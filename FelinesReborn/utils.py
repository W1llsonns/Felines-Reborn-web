from pathlib import Path

def parse_rates(path: str) -> dict:
    out = {}
    for line in Path(path).read_text(encoding="utf-8", errors="ignore").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or line.startswith("//"):
            continue
        if "=" not in line:
            continue
        key, val = line.split("=", 1)
        out[key.strip()] = val.strip()
    return out

def get_multiplier_from_list(raw: str, item_id: int, default: float = 1.0) -> float:
    for pair in raw.split(";"):
        pair = pair.strip()
        if not pair:
            continue
        left, right = pair.split(",", 1)
        if int(left.strip()) == item_id:
            return float(right.strip())
    return default