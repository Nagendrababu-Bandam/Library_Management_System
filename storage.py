"""Read and write project data as JSON."""
import json
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"

def load_data(file_name):
    path = DATA_DIR / file_name
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)

def save_data(file_name, records):
    DATA_DIR.mkdir(exist_ok=True)
    path = DATA_DIR / file_name
    with path.open("w", encoding="utf-8") as file:
        json.dump(records, file, indent=4)
