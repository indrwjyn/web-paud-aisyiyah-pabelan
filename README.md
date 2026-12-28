# Website PAUD 'Aisyiyah Pabelan

> **Disclaimer:** Website ini dibuat untuk tugas kuliah Pemrograman Web berbasis Framework, bukan website resmi PAUD 'Aisyiyah Pabelan.

## Identitas Kelompok
| No | Nama | NIM | GitHub |
|---|---|---|---|
| 1 | Raden Bagus Indra Wijaya Nugraha | L200240003 | `indrwjyn` |
| 2 | Muhammad Afif Haravi | L200240018 | `afif-510` |

## Objek yang Dipilih & Sumber Data
- **Nama:** PAUD 'Aisyiyah Pabelan (TK, KB & TPA)
- **Jenis:** AUM Pendidikan
- **Wilayah:** Jl. Mendungan RT 02 RW 05, Kelurahan Pabelan, Kecamatan Kartasura, Kabupaten Sukoharjo, Jawa Tengah 57162
- **Organisasi Induk:** Pimpinan Ranting 'Aisyiyah (PRA) Pabelan — PCA Kartasura, PDA Sukoharjo

| Data | Sumber | Tanggal Diambil | Pemberi Izin / Lisensi |
|---|---|---|---|
| Profil, visi, misi, tujuan, struktur pengurus, layanan | Dokumen fisik & wawancara pihak sekolah | 09-12-2026 | Emmy Rahayu Nur R., S.Pd (Guru Kelas A) |
| Foto gedung & kegiatan (tanpa wajah anak) | Dokumentasi langsung & papan nama sekolah | 09-12-2026 & 15-12-2026 | Emmy Rahayu Nur R., S.Pd (Guru Kelas A) |
| Logo & favicon Muhammadiyah (`Muhammadiyah.svg`) | Wikimedia Commons (`File:Muhammadiyah.svg`) — K. H. Siradj Dahlan, vektor oleh Hibensis | 19-12-2026 | Lisensi CC BY-SA 4.0 |

## Kode yang Dipakai Ulang dari Tugas 1
Kode dari Tugas 1 (Kelompok PCM Gatak, repo asal: https://github.com/hanif-510/Kelompok-PCM-Framework, salinan yang dipakai: https://github.com/indrwjyn/Kelompok-Framework-PCM-Gatak) yang dipakai ulang sebagai referensi pola: model `Berita`/`PesanMasuk`/`TautanTerkait`, konfigurasi Django Admin, pola seed idempotent, dan `settings.py` berbasis environment variable. Bagian lainnya ditulis baru.

## Kontribusi Anggota (Branch Ter-merge ke `main`)
Seluruh branch remote sudah tergabung ke `main` (`git branch -r --no-merged main` kosong):

### Raden Bagus Indra Wijaya Nugraha (`indrwjyn`)
- **Setup & Backend Core:** Inisialisasi backend dan frontend (`origin/setup/backend-init`, `origin/setup/frontend-init`), konfigurasi backend (`origin/feat/backend-config`), model profil & layanan (`origin/feat/models-profil-layanan`), Django Admin (`origin/feat/django-admin`), seed data (`origin/feat/seed-data`), endpoint API publik (`origin/feat/api-publik`), serta pengujian backend (`origin/test/backend-api`).
- **Frontend Publik & UI:** Layout bersama (`origin/feat/frontend-layout`), Beranda (`origin/feat/frontend-beranda`), Profil (`origin/feat/frontend-profil`), Layanan (`origin/feat/frontend-layanan`), Kontak (`origin/feat/frontend-kontak`), dark mode (`6a35b52`), kartu statistik di atas hero (`9b93854`), logo Muhammadiyah di navbar & footer (`034c8a6`), pembersihan `Muhammadiyah.jpg` (`e9cb9b7`), Swagger OpenAPI (`04eb15f`, `59c7209`), dan favicon logo Muhammadiyah (`0c3ec3c`).
- **Infrastruktur & Deployment:** Konfigurasi Docker pengembangan lokal (`5d6c9e5`), deployment produksi Vercel & Railway (PostgreSQL + Volume `/app/media`), registrasi domain `indraw.my.id` di IDwebhost, serta pengaturan DNS Cloudflare.

### Muhammad Afif Haravi (`afif-510`)
- **API Berita (`origin/afif/api-berita`, PR #13 & #14 — commit `9d51249`):**
  - Endpoint daftar dan detail berita publik (`/api/berita/` & `/api/berita/<slug>/`) di `backend/api/views.py`, `backend/api/serializers.py`, dan `backend/api/urls.py` dengan custom manager `terbit()` sehingga hanya berita berstatus `terbit` dengan `tanggal_terbit` tidak melewati waktu sekarang yang tampil.
  - `PageNumberPagination` (6 berita per halaman) dan `SearchFilter` (pencarian pada judul, ringkasan, dan isi tanpa membocorkan draf/jadwal masa depan).
  - Detail slug mengembalikan `404` untuk draf/jadwal masa depan dan menolak `POST` publik (`405 Method Not Allowed`).
  - Pemisahan `BeritaListSerializer` dan `BeritaDetailSerializer`.
- **Admin & Unit Test Berita (`origin/afif/berita-admin`):**
  - Pendaftaran model `Berita` di Django Admin (`backend/api/admin.py`, commit `229b6eb`).
  - Unit test model dan endpoint `Berita` (`backend/api/tests.py`, commit `b91abf4` — 5 test method `BeritaAPITest`: manager `terbit()`, pagination & field ringkas, pencarian aman, detail slug & `404`, serta penolakan `POST`).
- **Seed Data Berita (`origin/afif/seed-berita`, PR #17):** Penambahan data seed berita pada perintah `seed_data`.
- **Frontend Halaman Berita (`origin/afif/frontend-berita`, PR #18):** Halaman `BeritaPage` (`/berita`), `BeritaDetailPage` (`/berita/:slug`) di `frontend/src/App.jsx`, fungsi `getBerita` & `getBeritaDetail` di `frontend/src/lib/api.js`, serta section *Berita Terbaru* di Beranda.
- **Frontend Detail Layanan (`origin/afif/detail-layanan`):** Halaman baru `LayananDetailPage.jsx` (`/layanan/:slug`, `api.getLayananDetail(slug)`, `resolveMediaUrl`, pemisahan paragraf aman tanpa `dangerouslySetInnerHTML`, sidebar *Informasi Program*, loading state per-slug, penanganan `404` & error jaringan/server) serta pembaruan `LayananPage.jsx` (tautan ke `/layanan/:slug`, `resolveMediaUrl`, ringkasan `line-clamp-3`, penyelarasan field `kategori_label` & `rentang_usia`).
- **Model Agenda (`origin/afif/agenda-model`, PR #20 — commit `42bdbf7`):** Model dan migrasi `Agenda` untuk pengelolaan agenda kegiatan, dengan slug unik otomatis, validasi tanggal selesai, serta queryset/manager agenda aktif, mendatang, dan selesai.

## Arsitektur Sistem

```mermaid
flowchart TB
    User["Browser Pengguna<br/>(Desktop / HP)"]
    DNS["Cloudflare DNS<br/>(Registrar: IDwebhost — indraw.my.id)"]
    FE["Vercel<br/>Frontend Vite 8 + React<br/>[https://paud.indraw.my.id](https://paud.indraw.my.id)"]
    API["Railway<br/>Backend Django + DRF<br/>[https://api.indraw.my.id](https://api.indraw.my.id)"]
    DB[("Railway PostgreSQL<br/>Database Produksi")]
    Media[("Railway Volume<br/>/app/media")]

    User -.->|"Resolusi DNS"| DNS
    DNS -.->|"CNAME paud (DNS only)"| FE
    DNS -.->|"CNAME api (DNS only)"| API
    User -->|"HTTPS"| FE
    FE -->|"REST API (JSON / HTTPS)"| API
    User -->|"HTTPS (/admin & /api/docs)"| API
    API --> DB
    API --> Media
```

## Cara Menjalankan di Lokal

### 1. Dengan Docker (Pengembangan Lokal)
1. Clone repositori dan masuk ke direktorinya:
   ```bash
   git clone https://github.com/indrwjyn/web-paud-aisyiyah-pabelan.git
   cd web-paud-aisyiyah-pabelan
   ```
2. Salin `.env.example` menjadi `.env`; untuk lokal, biarkan `DJANGO_DEBUG=True` dan ganti `DJANGO_SECRET_KEY` dengan nilai acak.
3. Jalankan `docker compose up --build -d`.
4. Jalankan migrasi dan isi data awal:
   - `docker compose exec api python manage.py migrate`
   - `docker compose exec api python manage.py seed_data`
   - `docker compose exec api python manage.py createsuperuser`
5. Akses lokal:
   - Frontend: `http://localhost:3000`
   - Backend API: `http://localhost:8000/api/`
   - Dokumentasi API (Swagger): `http://localhost:8000/api/docs/`
   - Django Admin: `http://localhost:8000/admin/`
6. Gunakan `docker compose down` untuk mematikan container tanpa menghapus database (`docker compose down -v` akan **menghapus seluruh volume database & media**).

*(Dependensi backend dikelola menggunakan `uv` lewat `backend/pyproject.toml` dan `backend/uv.lock`. Frontend memakai React dan Vite `^8.4.3`, ter-build di produksi dengan `vite v8.4.4`.)*

### 2. Tanpa Docker (Lokal)
- **Backend (`backend/`):**
  1. Dari root repositori, salin `.env.example` menjadi `.env` (atur `DJANGO_DEBUG=True` dan `DJANGO_SECRET_KEY`).
  2. `cd backend && uv sync`
  3. `uv run python manage.py migrate`
  4. `uv run python manage.py seed_data`
  5. `uv run python manage.py runserver`
- **Frontend (`frontend/`):**
  1. Dari root repositori, `cd frontend && npm ci`
  2. Salin `.env.example` menjadi `.env` dan arahkan `VITE_API_BASE_URL` ke backend lokal (mis. `http://localhost:8000/api`).
  3. `npm run dev`

### 3. Pengujian Backend
```bash
cd backend && python manage.py test
```
Hasil pengujian terbaru: **42/42 test lulus** (`OK`).

## Fitur & Pengelolaan Konten
- **Halaman Publik (`https://paud.indraw.my.id`):** Beranda (`/`), Profil (`/profil`), Layanan & detail (`/layanan`, `/layanan/:slug`), Berita & detail (`/berita`, `/berita/:slug`), Kontak (`/kontak`), serta halaman 404.
- **Statistik Beranda:** 20 Peserta Didik, 3 Tenaga Pendidik, 3 Rombongan Belajar.
- **Autentikasi & Pengelolaan Data:**
  - Endpoint JWT backend (`djangorestframework-simplejwt`) tersedia di `POST /api/auth/token/` dan `POST /api/auth/token/refresh/` (*access token* 30 menit, *refresh token* 7 hari, rotasi aktif, header `Authorization: Bearer <token>`).
  - Pengelolaan data produksi dilakukan melalui **Django Admin** (`https://api.indraw.my.id/admin/`) dengan *session cookie* (`SESSION_COOKIE_SECURE = True` di produksi). Tidak ada halaman login/dashboard `/masuk` atau `/kelola` terpisah di frontend React pada rilis ini.
  - **Akun uji dosen:** Akun staf non-superuser `dosen_demo` dikirim terpisah melalui Google Classroom (password tidak disimpan di repositori maupun README).

## Konfigurasi Environment Variable
Seluruh kredensial dan konfigurasi sensitif disimpan di environment variable platform dan tidak di-commit ke repositori. Rujuk `.env.example` di root dan `frontend/.env.example`:
- **Backend:** `DJANGO_SECRET_KEY`, `DJANGO_DEBUG`, `DJANGO_ALLOWED_HOSTS`, `DJANGO_CSRF_TRUSTED_ORIGINS`, `CORS_ALLOWED_ORIGINS`, serta koneksi database PostgreSQL produksi (kosong = SQLite lokal).
- **Frontend:** `VITE_API_BASE_URL`.

## Domain, Registrar, DNS & Deployment Produksi

### Informasi Domain & Registrar
- **Nama Domain:** `indraw.my.id`
- **Registrar (resmi PANDI):** IDwebhost
- **Atas Nama:** Raden Bagus Indra Wijaya Nugraha (Personal)
- **Periode Registrasi:** 1 Tahun (`18/12/2026 – 18/12/2027`)
- **Pengelola DNS Aktif:** Cloudflare (plan Free; nameserver diarahkan ke Cloudflare, menu *Kelola DNS* bawaan IDwebhost tidak aktif)

### URL Produksi Aktif
- **Frontend (Vercel):** `https://paud.indraw.my.id` *(domain `https://indraw.my.id` dibiarkan tetap aktif)*
- **Backend API (Railway):** `https://api.indraw.my.id/api/`
- **Dokumentasi API (Swagger UI):** `https://api.indraw.my.id/api/docs/`
- **Skema OpenAPI:** `https://api.indraw.my.id/api/schema/`
- **Health Check:** `https://api.indraw.my.id/api/health/`
- **Panel Admin (Django Admin):** `https://api.indraw.my.id/admin/`
- **Database & Media:** PostgreSQL + Volume permanen `/app/media` (Railway)

### Alasan Pemilihan Platform & DNS
- **Vercel (Frontend):** Terintegrasi langsung dengan monorepo GitHub, build cepat, CDN global, dan HTTPS otomatis.
- **Railway (Backend, PostgreSQL & Media):** Mendukung deployment Django/Python (`uv`) dari GitHub, menyediakan PostgreSQL sekaligus **Volume permanen** (`/app/media`) agar file media unggahan tidak hilang saat *redeploy*, serta SSL/HTTPS otomatis.
- **Cloudflare (DNS Server):** Propagasi cepat, stabilitas tinggi lewat jaringan Anycast global, pengaturan record fleksibel, dan mendukung mode `DNS only` agar penerbitan SSL otomatis di Vercel dan Railway berjalan lancar.
- **IDwebhost (Registrar):** Registrar resmi PANDI di Indonesia untuk domain `.my.id` dengan dukungan pengarahan *custom nameserver* ke Cloudflare.

### Tabel Record DNS Aktif (Cloudflare)
| Tipe | Name | Content / Target | Proxy Status | TTL | Fungsi |
| :--- | :--- | :--- | :--- | :--- | :--- |
| CNAME | `paud` (`paud.indraw.my.id`) | `f687701fa91ebd59.vercel-dns-017.com` | DNS only | Auto | Subdomain frontend produksi (Vercel) |
| CNAME | `@` (`indraw.my.id`) | `f687701fa91ebd59.vercel-dns-017.com` | DNS only | Auto | Domain utama (Vercel, dibiarkan aktif) |
| CNAME | `api` (`api.indraw.my.id`) | `ou27hgl4.up.railway.app` | DNS only | Auto | Subdomain backend API (Railway) |
| TXT | `_railway-verify.api` (`_railway-verify.api.indraw.my.id`) | `railway-verify=718b78d5eedcdeba9a4c3c1bd999a781ca0daef824c880102d19cb54f4330908` | DNS only | Auto | Verifikasi kepemilikan domain Railway |

### Verifikasi Produksi Live (19 Desember 2026)
- **Endpoint API (CORS & HTTPS):** `profil/` (`200`, 218 ms), `layanan/` (`200`, 229 ms), `tautan/` (`200`, 225 ms), `berita/?page=1` (`200`, 237 ms).
- **Aset & Favicon:** `hero_gedung_depan.jpg` (`200`), `layanan_kb_pojok_baca.jpg` (`200`), `Muhammadiyah-BsWA4rJZ.svg` (`304`), dan favicon `/favicon.svg` (commit `0c3ec3c`) terkonfirmasi tampil di `https://paud.indraw.my.id`.
- **Alur end-to-end:** Semua halaman publik, pengiriman formulir kontak, dan pengecekan pesan di Django Admin telah diuji berjalan normal.
- **Output build frontend (`vite v8.4.4`, 2248 modules, 944 ms):** `dist/index.html` (`0.53 kB`), `dist/assets/index-pQrz2w7k.css` (`37.78 kB`), `dist/assets/index-MnIIjs2b.js` (`328.37 kB`), `dist/assets/Muhammadiyah-BsWA4rJZ.svg` (`70.25 kB`).

### CI/CD & Keamanan Autentikasi (JWT)
- **GitHub Actions CI:** Workflow .github/workflows/ci.yml menjalankan ackend-test dan rontend-build pada push/PR.
- **Penyimpanan token & risiko XSS:** Simpan access/refresh token secara hati-hati (hindari eksposur sensitif di log/URL; jika memakai memory/storage di SPA, pastikan sanitasi konten agar meminimalkan risiko XSS).
- **Token kedaluwarsa:** Tangani respons 401 dengan alur refresh token otomatis (jika tersedia) atau bersihkan token sisi klien; autentikasi staf dilakukan melalui Django Admin (`/admin/`), bukan rute frontend `/masuk`.