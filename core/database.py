import sqlite3
from pathlib import Path

class Database:
    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(self.path)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute("PRAGMA foreign_keys=ON")
        self.conn.execute("PRAGMA journal_mode=WAL")

    def initialize(self):
        self.conn.executescript("""
        CREATE TABLE IF NOT EXISTS schools (
          npsn TEXT PRIMARY KEY, name TEXT, level TEXT, status TEXT,
          address TEXT, village TEXT, district TEXT, city TEXT,
          province TEXT, postal_code TEXT, students_total INTEGER,
          teachers_total INTEGER, source TEXT, updated_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS students (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          local_student_id TEXT, school_npsn TEXT, student_name TEXT,
          parent_name TEXT, phone TEXT, nik TEXT, kk TEXT,
          source_label TEXT, imported_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
        CREATE INDEX IF NOT EXISTS idx_students_phone ON students(phone);
        CREATE INDEX IF NOT EXISTS idx_students_npsn ON students(school_npsn);
        """)
        self.conn.commit()

    def execute(self, sql, params=()):
        return self.conn.execute(sql, params)

    def commit(self):
        self.conn.commit()

    def close(self):
        self.conn.close()
