"""Validate CSV register without extra packages. Run: python tools/check_reference_register.py"""
import csv
from pathlib import Path
path = Path(__file__).resolve().parents[1] / "01_Literature" / "references.csv"
required = {"Reference_ID", "Title", "Verification_Status", "DOI", "URL"}
with path.open(encoding="utf-8-sig", newline="") as stream:
    reader = csv.DictReader(stream)
    assert required.issubset(reader.fieldnames or []), "Missing columns"
    rows = list(reader)
ids = [r["Reference_ID"].strip() for r in rows]
assert all(ids), "Empty reference ID"
assert len(ids) == len(set(ids)), "Duplicate reference ID"
allowed = {"candidate_needs_verification", "publisher_link_known", "crossref_metadata_screened", "verified_full", "excluded"}
assert all(r["Verification_Status"] in allowed for r in rows), "Invalid verification status"
print(f"OK: {len(rows)} registered candidate / technical entries; {sum(r['Verification_Status']=='verified_full' for r in rows)} marked fully verified.")
