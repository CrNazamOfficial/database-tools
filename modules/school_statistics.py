def school_statistics(db, npsn):
    row = db.execute("SELECT npsn,name,students_total,teachers_total,source,updated_at FROM schools WHERE npsn=?", (npsn,)).fetchone()
    if not row:
        return {"status":"NOT_FOUND","npsn":npsn,"note":"Import a trusted school CSV first."}
    return {"status":"OK","npsn":row["npsn"],"school":row["name"],
            "students_total":row["students_total"] if row["students_total"] is not None else "not provided",
            "teachers_total":row["teachers_total"] if row["teachers_total"] is not None else "not provided",
            "source":row["source"],"updated_at":row["updated_at"]}
