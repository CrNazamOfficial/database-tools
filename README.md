# Database Tools

CLI Python untuk:
- pencarian sekolah berdasarkan NPSN dari CSV ekspor resmi atau CSV milik pengguna;
- ringkasan jumlah siswa/guru jika kolom tersedia pada sumber;
- impor dan pencarian terbatas pada dataset siswa lokal yang memang dimiliki/diizinkan;
- validasi panjang/format NIK dan KK (bukan verifikasi Dukcapil);
- pemeriksaan file gambar berizin (bukan pengenalan identitas biometrik);
- ekspor hasil operasi ke TXT.

## Batasan penting

Aplikasi ini **tidak** melakukan dump massal data siswa, mengambil nama orang tua dari NPSN, mencari NIK/KK dari nomor telepon/foto, atau mengakses sistem Dukcapil/Dapodik tertutup. NPSN adalah pengenal sekolah, bukan kunci akses ke data pribadi siswa. Informasi siswa hanya dapat diimpor dari dataset lokal yang pengguna berwenang memproses. Hindari memasukkan data anak yang tidak diperlukan.

## Struktur CSV sekolah

Header yang dikenali: `npsn`, `nama_sekolah`/`name`, `jenjang`/`level`, `status`, `alamat`/`address`, `desa`, `kecamatan`, `kabupaten`/`kota`, `provinsi`, `kode_pos`, `jumlah_siswa`/`students_total`, `jumlah_guru`/`teachers_total`.

Gunakan hanya ekspor yang diperoleh dari kanal resmi dan sesuai ketentuan sumber. Format portal dapat berubah; unduh ekspor CSV/XLSX dari portal resmi yang menyediakan data sekolah, lalu ubah ke CSV dengan header di atas. Tidak ada endpoint API resmi yang di-hardcode karena ketersediaan dan ketentuannya dapat berubah.

## CSV siswa lokal (opsional)

Header minimal `student_name`; kolom opsional: `local_student_id`, `school_npsn`, `parent_name`, `phone`, `nik`, `kk`. Data contoh hanya dummy. Jangan commit data nyata ke GitHub.

## Termux

```bash
pkg update -y && pkg upgrade -y
pkg install python git -y
git clone https://github.com/CrNazamOfficial/database-tools.git
cd database-tools
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

## Linux (Debian/Ubuntu/Kali)

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip git
git clone https://github.com/CrNazamOfficial/database-tools.git
cd database-tools
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

## Penggunaan

1. Ambil ekspor CSV sekolah dari sumber resmi atau gunakan CSV sendiri.
2. Menu `2` untuk impor sekolah.
3. Menu `1` untuk mencari NPSN dan menyimpan TXT.
4. Menu `3` untuk ringkasan sekolah.
5. Menu `4` hanya untuk dataset siswa yang memang berizin dan disimpan lokal.
6. Menu `5` mencari nomor hanya di dataset lokal tersebut.
7. Menu `6`/`7` hanya memeriksa format 16 digit, bukan memastikan NIK/KK valid di pemerintah.
8. Menu `8` hanya memastikan dua file gambar dapat dibaca; tidak mengidentifikasi wajah.

## Uji

```bash
python -m unittest discover -s tests -v
```

## File hasil

TXT otomatis dibuat di `results/`, misalnya `NPSN_12345678_YYYYMMDD_HHMMSS.txt`. Direktori database, hasil, dan log diabaikan Git melalui `.gitignore`. Batasi akses perangkat karena hasil dapat berisi informasi internal.

## Catatan kompatibilitas

Core memakai standard library Python. Pillow digunakan untuk pemeriksaan gambar sederhana. Aplikasi tidak menjanjikan data selalu tersedia: kelengkapan bergantung pada kolom dan tanggal ekspor sumber.
