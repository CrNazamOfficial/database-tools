import csv
from pathlib import Path
from core.validator import digits_only

REQUIRED = {"student_name"}
ALLOWED = {"local_student_id","school_npsn","student_name","parent_name","phone","nik","kk"}

def import_students_csv(db, filename):
    path = Path(filename)
    if not path.is_file():
        raise FileNotFoundError(path)
    count = 0
    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        headers = {h.strip().lower() for h in (reader.fieldnames or [])}
        if not REQUIRED.issubset(headers):
            raise ValueError("CSV requires a student_name column.")
        for raw in reader:
            row = {(k or "").strip().lower(): (v or "").strip() for k,v in raw.items()}
            values = [row.get(k, "") for k in ("local_student_id","school_npsn","student_name","parent_name","phone","nik","kk")]
            values[4] = digits_only(values[4])
            if not values[2]:
                continue
            db.execute("""INSERT INTO students
              (local_student_id,school_npsn,student_name,parent_name,phone,nik,kk,source_label)
              VALUES (?,?,?,?,?,?,?,?)""", values + ["authorized_local_import"])
            count += 1
    db.commit()
    return count
