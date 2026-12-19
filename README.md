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
| Logo & favicon Muhammadiyah (`Muhammadiyah.svg`) | Wikimedia Commons (`File:Muhammadiyah.svg`) — K. H. Siradj Dahlan, vektor oleh Hibensis | - | Lisensi CC BY-SA 4.0 |

## Kode yang Dipakai Ulang dari Tugas 1
Kode dari Tugas 1 (Kelompok PCM Gatak, repo asal: https://github.com/hanif-510/Kelompok-PCM-Framework, salinan yang dipakai: https://github.com/indrwjyn/Kelompok-Framework-PCM-Gatak) yang dipakai ulang: model `Berita`/`Agenda`/`PesanMasuk`/`TautanTerkait`, konfigurasi admin, pola seed idempotent, `settings.py` berbasis env, `backend/Dockerfile.local`, dan `docker-compose.yml`. Bagian lainnya ditulis baru.

## Kontribusi Anggota (Branch Ter-merge ke `main`)
Seluruh branch remote sudah tergabung ke `main` (`git branch -r --no-merged main` kosong):

| Anggota | Branch / Area Kontribusi |
|---|---|
| Raden Bagus Indra Wijaya Nugraha (`indrwjyn`) | Setup backend/frontend (`origin/setup/backend-init`, `origin/setup/frontend-init`), backend core & pengujian (`origin/feat/backend-config`, `origin/feat/models-profil-layanan`, `origin/feat/django-admin`, `origin/feat/seed-data`, `origin/feat/api-publik`, `origin/test/backend-api`), halaman publik frontend (`origin/feat/frontend-layout`, `origin/feat/frontend-beranda`, `origin/feat/frontend-profil`, `origin/feat/frontend-layanan`, `origin/feat/frontend-kontak`), favicon logo Muhammadiyah (`0c3ec3c`), konfigurasi Docker lokal, serta deployment produksi, domain IDwebhost, dan DNS Cloudflare |
| Muhammad Afif Haravi (`afif-510`) | API & admin berita, seed berita, halaman berita, dan detail layanan (`origin/afif/api-berita`, `origin/afif/berita-admin`, `origin/afif/detail-layanan`, `origin/afif/frontend-berita`, `origin/afif/seed-berita`) |

## Domain & Konfigurasi DNS
- **Nama Domain:** `indraw.my.id`
- **Registrar (Resmi PANDI):** IDwebhost
- **Periode Registrasi:** 1 Tahun (18/12/2026 – 18/12/2027)
- **Pengelola DNS Aktif:** Cloudflare (plan Free; nameserver diarahkan ke Cloudflare, menu Kelola DNS IDwebhost tidak aktif)

| Tipe | Name | Content / Target | Proxy Status | TTL | Fungsi |
| :--- | :--- | :--- | :--- | :--- | :--- |
| CNAME | `paud` (`paud.indraw.my.id`) | `f687701fa91ebd59.vercel-dns-017.com` | DNS only | Auto | Subdomain frontend produksi (Vercel) |
| CNAME | `@` (`indraw.my.id`) | `f687701fa91ebd59.vercel-dns-017.com` | DNS only | Auto | Domain utama (Vercel, dibiarkan aktif) |
| CNAME | `api` (`api.indraw.my.id`) | `ou27hgl4.up.railway.app` | DNS only | Auto | Subdomain backend API (Railway) |
| TXT | `_railway-verify.api` (`_railway-verify.api.indraw.my.id`) | `railway-verify=718b78d5eedcdeba9a4c3c1bd999a781ca0daef824c8` | DNS only | Auto | Verifikasi kepemilikan domain Railway |

## Arsitektur Sistem

```mermaid
flowchart TB
    User["Browser Pengguna<br/>(Desktop / HP)"]
    DNS["Cloudflare DNS<br/>(Registrar: IDwebhost — indraw.my.id)"]
    FE["Vercel<br/>Frontend Vite v8.4.4 + React<br/>[https://paud.indraw.my.id](https://paud.indraw.my.id)"]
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
