
import json
from pathlib import Path
from typing import List, Dict

DATA_DIR = Path("../data")
LEDGER_PATH = DATA_DIR / "ledger.json"

def load_ledger() -> List[Dict]:
    if not LEDGER_PATH.exists():
        return []
    with open(LEDGER_PATH, "r") as f:
        return json.load(f)

def save_ledger(records: List[Dict]) -> None:
    with open(LEDGER_PATH, "w") as f:
        json.dump(records, f, indent=2)

def add_claim(claim: Dict) -> None:
    ledger = load_ledger()
    ledger.append(claim)
    save_ledger(ledger)

def update_status(claim_id: str, new_status: str) -> None:
    ledger = load_ledger()
    for entry in ledger:
        if entry["id"] == claim_id:
            entry["status"] = new_status
            break
    save_ledger(ledger)

def get_all() -> List[Dict]:
    return load_ledger()
