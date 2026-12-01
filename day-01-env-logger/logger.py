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

def save_to_json(data: dict, output_path: Path) -> None:
    """Writes a dictionary to a formatted JSON file."""
    with output_path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
    print(f"Telemetry successfully saved to {output_path}")

if __name__ == "__main__":
    telemetry = collect_system_telemetry()
    output_file =  Path(__file__).parent / "system_telemetry.json"
    save_to_json(telemetry, output_file) 