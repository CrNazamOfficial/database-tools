from core.validator import digits_only

def lookup_phone(db, phone):
    normalized = digits_only(phone)
    if len(normalized) < 8 or len(normalized) > 15:
        raise ValueError("Phone number must contain 8-15 digits.")
    rows = db.execute("SELECT local_student_id,school_npsn,student_name FROM students WHERE phone=?", (normalized,)).fetchall()
    # Do not reveal parent names, NIK, KK, or other sensitive fields in routine lookup.
    return {"query_last4":normalized[-4:],"match_count":len(rows),
            "matches":[{"local_student_id":r["local_student_id"],"school_npsn":r["school_npsn"],"student_name":r["student_name"]} for r in rows],
            "scope":"local authorized dataset only"}
