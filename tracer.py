import json
from datetime import datetime
from pathlib import Path


TRACE_DIR = Path("traces")


def save_trace(data):
    TRACE_DIR.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    filename = TRACE_DIR / f"trace_{timestamp}.json"

    trace = {
        "timestamp": datetime.now().isoformat(),
        **data,
    }

    with open(filename, "w") as file:
        json.dump(trace, file, indent=2)

    return filename