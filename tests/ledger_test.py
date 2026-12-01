import json
from pathlib import Path

from src.ledger import add_claim, update_status, get_ledger

def test_ledger_operations(tmp_path):
    # Set up a temporary data directory
    data_dir = tmp_path / "data"
    data_dir.mkdir()
    (data_dir / "ledger.ledger.ledger")  # placeholder to trigger existence check
    # Override module constants for test isolation
    import src.ledger as ledger_mod
    original_data_dir = ledger_mod.DATA_DIR
    ledger_mod.DATA_DIR = data_dir
    original_ledger_path = ledger_mod.LEDGER_PATH
    ledger_mod.LEDGER_PATH = data_dir / "ledger.json"

    try:
        # Add a claim
        claim = {
            "id": "c1",
            "person_id": "P1",
            "full_name": "John Doe",
            "birth_yr": "1850",
            "status": "hypothesis"
        }
        add_claim(claim)
        ledger = get_ledger()
        assert len(ledger) == 1
        assert ledger[0]["id"] == "c1"
        assert ledger[0]["status"] == "hypothesis"

        # Update status
        update_status("c1", "proved")
        ledger = get_ledger()
        assert ledger[0]["status"] == "proved"
    finally:
        # Restore constants
        ledger_mod.DATA_DIR = original_data_dir
        ledger_mod.LEDGER_PATH = original_ledger_path
