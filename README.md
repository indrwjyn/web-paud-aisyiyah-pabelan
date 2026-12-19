# Website PAUD 'Aisyiyah Pabelan

> **Disclaimer:** Website ini dibuat untuk tugas kuliah Pemrograman Web berbasis Framework, bukan website resmi PAUD 'Aisyiyah Pabelan.

## Identitas Kelompok
| No | Nama | NIM | GitHub |
|---|---|---|---|
| 1 | Raden Bagus Indra Wijaya Nugraha | L200240003 | `indrwjyn` |
| 2 | Muhammad Afif Haravi | L200240018 | `afif-510` |

## Objek yang Dipilih & Sumber Data
- **Nama:** PAUD 'Aisyiyah Pabelan (KB & TK)
- **Jenis:** AUM Pendidikan
- **Wilayah:** Mendungan, Pabelan, Kartasura, Sukoharjo
- **Organisasi Induk:** 'Aisyiyah Ranting Pabelan

| Data | Sumber | Tanggal Diambil | Pemberi Izin / Lisensi |
|---|---|---|---|
| Profil, visi, misi, struktur pengurus, layanan | Dokumen & wawancara pihak sekolah | 09-12-2026 | [Isi nama lengkap & jabatan narasumber/pengurus] |
| Foto gedung & kegiatan (tanpa wajah anak) | Dokumentasi langsung | 09-12-2026 / 15-12-2026 | [Isi nama lengkap & jabatan narasumber/pengurus] |
| Logo Muhammadiyah | Wikimedia Commons (`File:Muhammadiyah.svg`) — K. H. Siradj Dahlan, vektor oleh Hibensis | - | Lisensi CC BY-SA 4.0 |

## Kode yang Dipakai Ulang dari Tugas 1
Kode dari Tugas 1 (Kelompok PCM Gatak, repo asal: https://github.com/hanif-510/Kelompok-PCM-Framework, salinan yang dipakai: https://github.com/indrwjyn/Kelompok-Framework-PCM-Gatak) yang dipakai ulang: model `Berita`/`Agenda`/`PesanMasuk`/`TautanTerkait`, konfigurasi admin, pola seed idempotent, `settings.py` berbasis env, `backend/Dockerfile.local`, dan `docker-compose.yml`. Bagian lainnya ditulis baru.

## Cara Menjalankan dengan Docker (Lokal)
1. Clone repositori lalu masuk ke foldernya.
2. Salin file konfigurasi lingkungan: `cp .env.example .env`, lalu pastikan `DJANGO_DEBUG=True` (atau `DJANGO_SECRET_KEY` sudah diisi agar server Django tidak menolak start).
3. Jalankan `docker compose up --build`.
4. Jalankan migrasi dan isi data awal (jika database masih kosong):
   - `docker compose exec backend .venv/bin/python manage.py migrate`
   - `docker compose exec backend .venv/bin/python manage.py seed_data`
   - `docker compose exec backend .venv/bin/python manage.py createsuperuser`
5. Akses aplikasi lokal:
   - Frontend: `http://localhost:5173`
   - Backend API: `http://localhost:8000/api/`
   - Dokumentasi API (Swagger): `http://localhost:8000/api/docs/`
   - Django Admin: `http://localhost:8000/admin/`
6. **Catatan volume data:** Gunakan `docker compose down` untuk mematikan container tanpa menghapus database. Perintah `docker compose down -v` akan **menghapus seluruh volume database & media**.

*(Pengelolaan dependensi backend menggunakan `uv` lewat `backend/pyproject.toml` dan `backend/uv.lock` dengan Python `>=3.12`, Django 6.x, DRF `>=3.17`, dan `drf-spectacular`.)*

## Autentikasi & Penyimpanan Token (JWT)
Backend menyediakan autentikasi JWT melalui `djangorestframework-simplejwt` (`POST /api/auth/token/` dan `POST /api/auth/token/refresh/`):
- **Konfigurasi token:** Masa berlaku *access token* **30 menit**, *refresh token* **7 hari** (`ROTATE_REFRESH_TOKENS = True`), dikirim melalui header `Authorization: Bearer <token>`.
- **Penyimpanan sisi klien (jika menggunakan halaman `/masuk`):** Token JWT disimpan di `localStorage` browser.
   - **Risiko:** Rentan terhadap serangan *Cross-Site Scripting* (XSS) apabila terdapat celah injeksi skrip.
   - **Penanganan kedaluwarsa:** Saat *access token* kedaluwarsa (respons `401 Unauthorized`), pengguna diarahkan kembali ke `/masuk` (atau *access token* diperbarui otomatis melalui `/api/auth/token/refresh/` sesuai implementasi).
- **Akses admin bawaan:** Pengelolaan data produksi juga tersedia melalui Django Admin (`/admin/`) menggunakan *session cookie* (`SESSION_COOKIE_SECURE = True` di produksi).

## Domain, DNS & Deployment Produksi
- **Frontend:** `https://indraw.my.id` (Vercel)
- **Backend API:** `https://api.indraw.my.id/api/` (Railway)
- **Dokumentasi API (Swagger / OpenAPI):** `https://api.indraw.my.id/api/docs/` & `https://api.indraw.my.id/api/schema/` (Railway)
- **Admin Panel & Health Check:** `https://api.indraw.my.id/admin/` & `https://api.indraw.my.id/api/health/` (Railway)
- **DNS:** Cloudflare
- **Database & Media:** PostgreSQL + Volume permanen `/app/media` (Railway)
- **Akun uji dosen:** Akun staf `dosen_demo` untuk akses Django Admin dikirim terpisah melalui Google Classroom (password tidak dicantumkan di repositori).