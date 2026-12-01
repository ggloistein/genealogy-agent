"""
Simplified GEDCOM generation for the genealogy project.
"""
import json
from pathlib import Path
from typing import List, Dict

DATA_DIR = Path("../data")
GEDCOM_PATH = DATA_DIR / "tree.ged"

def write_gedcom(claims: List[Dict]) -> Path:
    """
    Very naive GEDCOM writer: each claim is treated as a new individual.
    In a real implementation you'd link IDs and handle multiple facts.
    """
    lines: List[str] = []
    id_counter = 1

    # Map claim ID to GEDCOM ID
    id_map: Dict[str, int] = {}

    # Family structures are simplified: spouses only
    for claim in claims:
        person_id = claim.get("person_id", f"P{id_counter}")
        if person_id not in id_map:
            id_map[person_id] = id_counter
            id_counter += 1
        # Add INDI record
        name = claim.get("full_name", "Unknown")
        born = claim.get("birth_year", "")
        died = claim.get("death_year", "")
        lines.append(f"1 {person_id} INDI")
        lines.append(f"2 NAME {name}")
        if born:
            lines.append(f"2 BIRT {born}")
        if died:
            lines.append(f"2 DEAT {died}")

        # If claim has a spouse relationship, add FAM and HUSB/ WIFE
        if claim.get("spouse_id"):
            # add FAM record
            spouse_id = f"F{id_counter}"
            id_counter += 1
            lines.append(f"1 {person_id} FAM {spouse_id}")
            lines.append(f"1 {spouse_id} INDI")
            lines.append(f"2 NAME {claim.get('spouse_name', 'Unknown')}")
            lines.append(f"2 BIRT {claim.get('spouse_birth_year', '')}")
            if claim.get('spouse_death_year'):
                lines.append(f"2 DEAT {claim.get('spouse_death_year')}")
            # link IDs
            id_map[claim["spouse_id"]] = int(spouse_id.split('F')[1])  # not robust but for demo

    # Write file
    with open(GEDCOM_PATH, "w") as f:
        f.write("\n".join(lines))
    return GEDCOM_PATH
