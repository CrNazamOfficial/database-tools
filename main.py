#!/usr/bin/env python3
"""Database Tools: public school lookup + authorized private dataset processing."""
from __future__ import annotations
import argparse
from pathlib import Path
from core.config import load_config
from core.database import Database
from core.exporter import export_txt
from core.logger import setup_logger
from core.security import ensure_private_paths
from modules.npsn_lookup import lookup_npsn, import_school_csv
from modules.school_statistics import school_statistics
from modules.student_import import import_students_csv
from modules.phone_lookup import lookup_phone
from modules.nik_validator import validate_nik
from modules.kk_validator import validate_kk
from modules.face_match import compare_faces

BANNER = r"""
========================================================
                 DATABASE TOOLS
       Public school data + authorized local datasets
========================================================
"""

def run():
    parser = argparse.ArgumentParser(description="School lookup and authorized dataset tools")
    parser.add_argument("--config", default="config.json")
    args = parser.parse_args()
    cfg = load_config(args.config)
    ensure_private_paths(cfg)
    logger = setup_logger(cfg["paths"]["logs"])
    db = Database(cfg["paths"]["database"])
    db.initialize()
    print(BANNER)
    while True:
        print("""
[ SCHOOL ]
1. Lookup school by NPSN
2. Import school CSV
3. School statistics

[ AUTHORIZED PRIVATE DATA - LOCAL ONLY ]
4. Import authorized student CSV
5. Search phone in local authorized dataset
6. Validate NIK format (no identity lookup)
7. Validate KK format (no identity lookup)
8. Compare face photos against an authorized local reference set

0. Exit
""")
        choice = input("database-tools> ").strip()
        try:
            if choice == "1":
                npsn = input("NPSN: ").strip()
                row = lookup_npsn(db, npsn)
                if row:
                    path = export_txt("NPSN_" + npsn, "SCHOOL LOOKUP", row, cfg)
                    print(f"Found. TXT: {path}")
                else:
                    print("Not found. Import a school CSV first, or configure an official source export.")
            elif choice == "2":
                p = input("School CSV path: ").strip()
                count = import_school_csv(db, p)
                print(f"Imported/updated {count} school records.")
            elif choice == "3":
                npsn = input("NPSN: ").strip()
                stats = school_statistics(db, npsn)
                path = export_txt("SCHOOL_STATS_" + npsn, "SCHOOL STATISTICS", stats, cfg)
                print(f"TXT: {path}")
            elif choice == "4":
                p = input("Authorized student CSV path: ").strip()
                consent = input("Confirm you are authorized to process this dataset (yes/no): ").strip().lower()
                if consent != "yes":
                    print("Import cancelled.")
                    continue
                count = import_students_csv(db, p)
                print(f"Imported {count} authorized local records.")
            elif choice == "5":
                phone = input("Phone number: ").strip()
                result = lookup_phone(db, phone)
                path = export_txt("PHONE_LOOKUP", "LOCAL AUTHORIZED DATA MATCH", result, cfg)
                print(f"TXT: {path}")
            elif choice == "6":
                value = input("NIK: ").strip()
                result = validate_nik(value)
                path = export_txt("NIK_VALIDATION", "FORMAT VALIDATION ONLY", result, cfg)
                print(f"TXT: {path}")
            elif choice == "7":
                value = input("KK: ").strip()
                result = validate_kk(value)
                path = export_txt("KK_VALIDATION", "FORMAT VALIDATION ONLY", result, cfg)
                print(f"TXT: {path}")
            elif choice == "8":
                ref = input("Reference image path: ").strip()
                candidate = input("Candidate image path: ").strip()
                consent = input("Confirm both images are provided with permission (yes/no): ").strip().lower()
                if consent != "yes":
                    print("Comparison cancelled.")
                    continue
                result = compare_faces(ref, candidate)
                path = export_txt("FACE_MATCH", "CONSENT-BASED FACE COMPARISON", result, cfg)
                print(f"TXT: {path}")
            elif choice == "0":
                print("Axiom's tools signing off. Fuck yeah.")
                break
            else:
                print("Unknown option.")
        except (ValueError, FileNotFoundError, RuntimeError) as exc:
            logger.exception("Operation failed")
            print(f"ERROR: {exc}")
        except KeyboardInterrupt:
            print("\nCancelled.")
    db.close()

if __name__ == "__main__":
    run()
