import tempfile, unittest
from pathlib import Path
from core.database import Database
from modules.npsn_lookup import import_school_csv, lookup_npsn
from modules.nik_validator import validate_nik
from modules.kk_validator import validate_kk

class CoreTests(unittest.TestCase):
    def test_nik_format(self):
        self.assertTrue(validate_nik("1234567890123456")["format_valid"])
        self.assertFalse(validate_nik("123")["format_valid"])
    def test_kk_format(self):
        self.assertTrue(validate_kk("1234567890123456")["format_valid"])
    def test_school_csv_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            db=Database(Path(d)/"db.sqlite"); db.initialize()
            p=Path(d)/"schools.csv"
            p.write_text("npsn,nama_sekolah,jenjang,status,provinsi\n12345678,Contoh SD,SD,Negeri,Banten\n",encoding="utf-8")
            self.assertEqual(import_school_csv(db,p),1)
            self.assertEqual(lookup_npsn(db,"12345678")["name"],"Contoh SD")
            db.close()

if __name__ == "__main__": unittest.main()
