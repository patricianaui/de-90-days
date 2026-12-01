import json
import platform
import sys
from datetime import datetime, timezone
from pathlib import Path


def collect_system_telemetry() -> dict:
    """Collects basic environment metadata as a dictionary."""
    return {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "os": platform.system(),
        "os_release": platform.release(),
        "machine_arch": platform.machine(),
        "python_version": sys.version.split()[0],
        "working_directory": str(Path.cwd()),
    }

def append_to_jsonl(data: dict, output_path: Path) -> None:
    """Appends a dictionary as a single JSON line."""
    with output_path.open("a", encoding="utf-8") as file:
        file.write(json.dumps(data) + "\n")
    print(f"Telemetry appended to {output_path}")

if __name__ == "__main__":
    telemetry = collect_system_telemetry()
    output_file =  Path(__file__).parent / "system_telemetry.jsonl"
    append_to_json(telemetry, output_file) 