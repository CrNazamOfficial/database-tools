import csv
from pathlib import Path
from core.validator import valid_npsn

FIELD_MAP = {
 "npsn":"npsn", "nama":"name", "nama_sekolah":"name", "name":"name",
 "jenjang":"level", "level":"level", "status":"status", "alamat":"address",
 "address":"address", "desa":"village", "kelurahan":"village",
 "kecamatan":"district", "kabupaten":"city", "kota":"city",
 "provinsi":"province", "province":"province", "kode_pos":"postal_code",
 "jumlah_siswa":"students_total", "students_total":"students_total",
 "jumlah_guru":"teachers_total", "teachers_total":"teachers_total"
}

def import_school_csv(db, filename):
    path = Path(filename)
    if not path.is_file():
        raise FileNotFoundError(path)
    count = 0
    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            raise ValueError("CSV must have a header row.")
        for raw in reader:
            row = {}
            for key, value in raw.items():
                normalized = (key or "").strip().lower().replace(" ", "_")
                if normalized in FIELD_MAP:
                    row[FIELD_MAP[normalized]] = (value or "").strip()
            npsn = row.get("npsn", "")
            if not valid_npsn(npsn):
                continue
            for numeric in ("students_total", "teachers_total"):
                try: row[numeric] = int(row[numeric]) if row.get(numeric) else None
                except ValueError: row[numeric] = None
            columns = ["npsn","name","level","status","address","village","district","city","province","postal_code","students_total","teachers_total"]
            values = [row.get(c) for c in columns] + ["user_supplied_or_official_export"]
            db.execute(f"""INSERT INTO schools ({','.join(columns)},source)
              VALUES ({','.join('?' for _ in values)})
              ON CONFLICT(npsn) DO UPDATE SET
              {','.join(c+'=excluded.'+c for c in columns[1:])},
              source=excluded.source, updated_at=CURRENT_TIMESTAMP""", values)
            count += 1
    db.commit()
    return count

def lookup_npsn(db, npsn):
    if not valid_npsn(npsn):
        raise ValueError("NPSN must contain exactly 8 digits.")
    row = db.execute("SELECT * FROM schools WHERE npsn=?", (npsn,)).fetchone()
    return dict(row) if row else None
