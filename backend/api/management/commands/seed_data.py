from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.core.management.base import BaseCommand

from api.models import Layanan, Pengurus, Profil, TautanTerkait

SEED_ASSETS_DIR = Path(settings.BASE_DIR) / "seed_assets"

PROFIL_DATA = {
    "nama": "PAUD 'Aisyiyah Pabelan",
    "nama_singkat": "PAUD 'Aisyiyah Pabelan",
    "tagline": "Pendidikan Anak Usia Dini di Bawah Naungan 'Aisyiyah Ranting Pabelan",
    "organisasi_induk": "'Aisyiyah Ranting Pabelan",
    "tentang": (
        "PAUD 'Aisyiyah Pabelan merupakan Amal Usaha 'Aisyiyah di bidang pendidikan anak usia "
        "dini yang berlokasi di Kelurahan Pabelan, Kecamatan Kartasura, Kabupaten Sukoharjo. "
        "Lembaga ini menyelenggarakan layanan Taman Kanak-Kanak (TK), Kelompok Bermain (KB), "
        "dan Taman Penitipan Anak (TPA) dengan pilihan kelas reguler maupun fullday."
    ),
    "sejarah": "",
    "visi": "",
    "misi": "",
    "tujuan": "",
    "alamat": (
        "Jl. Mendungan RT 02 RW 05, Kelurahan Pabelan, "
        "Kecamatan Kartasura, Kabupaten Sukoharjo, Jawa Tengah 57162"
    ),
    "telepon": "0858-4240-8677 / (0271) 7089283",
    "email": "",
    "jam_operasional": "Kelas Reguler: 07.30–11.30 WIB | Kelas Fullday: 07.30–15.00 WIB",
    "jumlah_peserta_didik": 20,
    "jumlah_guru": 3,
    "jumlah_rombel": 3,
}

PENGURUS_DATA = [
    {
        "nama": "Dra. Hj. Purwaningsih",
        "jabatan": "Ketua 'Aisyiyah Ranting Pabelan",
        "kategori": Pengurus.Kategori.PENGURUS,
        "periode": "2022–2027",
        "urutan": 1,
    },
    {
        "nama": "Dra. Hj. Endang Susilowati",
        "jabatan": "Ketua PAUD Dasmen PRA Pabelan",
        "kategori": Pengurus.Kategori.PENGURUS,
        "periode": "2022–2027",
        "urutan": 2,
    },
    {
        "nama": "Dian Ardiyani",
        "jabatan": "Ketua Komite Sekolah",
        "kategori": Pengurus.Kategori.PENGURUS,
        "periode": "2022–2027",
        "urutan": 3,
    },
    {
        "nama": "Erni Widaningrum, S.Pd",
        "jabatan": "Kepala Sekolah",
        "kategori": Pengurus.Kategori.PENDIDIK,
        "periode": "TMT 2016–Sekarang",
        "urutan": 4,
    },
    {
        "nama": "Emmy Rahayu Nur R., S.Pd",
        "jabatan": "Guru Kelompok A",
        "kategori": Pengurus.Kategori.PENDIDIK,
        "periode": "TMT 1982–Sekarang",
        "urutan": 5,
    },
    {
        "nama": "Ria Ayu Rizki Nur F., S.Pd",
        "jabatan": "Guru Kelompok B",
        "kategori": Pengurus.Kategori.PENDIDIK,
        "periode": "TMT 2019–Sekarang",
        "urutan": 6,
    },
    {
        "nama": "Siti Rohmatun",
        "jabatan": "Tata Usaha",
        "kategori": Pengurus.Kategori.PENDIDIK,
        "periode": "TMT 2023–Sekarang",
        "urutan": 7,
    },
]

LAYANAN_DATA = [
    {
        "slug": "taman-kanak-kanak",
        "nama": "Taman Kanak-Kanak (TK)",
        "kategori": Layanan.Kategori.PROGRAM,
        "rentang_usia": "Kelompok A (4–5 tahun) & Kelompok B (5–6 tahun)",
        "jadwal": "Reguler 07.30–11.30 WIB / Fullday 07.30–15.00 WIB",
        "ringkasan": (
            "Layanan pendidikan jenjang TK yang terbagi menjadi Kelompok A dan Kelompok B."
        ),
        "deskripsi": (
            "Program Taman Kanak-Kanak (TK) PAUD 'Aisyiyah Pabelan melayani peserta didik "
            "Kelompok A (usia 4–5 tahun) dan Kelompok B (usia 5–6 tahun) dengan pembelajaran "
            "berbasis nilai keislaman dan kesiapan menuju jenjang sekolah dasar."
        ),
        "foto_aset": "layanan_tk_ruang_kelas.jpg",
        "urutan": 1,
    },
    {
        "slug": "kelompok-bermain",
        "nama": "Kelompok Bermain (KB)",
        "kategori": Layanan.Kategori.PROGRAM,
        "rentang_usia": "Usia 3–4 tahun",
        "jadwal": "Reguler 07.30–11.30 WIB / Fullday 07.30–15.00 WIB",
        "ringkasan": "Layanan pendidikan anak usia dini melalui kegiatan bermain yang terarah.",
        "deskripsi": (
            "Program Kelompok Bermain (KB) diperuntukkan bagi anak usia 3–4 tahun untuk "
            "mendukung tumbuh kembang motorik, sosial, bahasa, dan pembiasaan karakter sejak dini."
        ),
        "foto_aset": "layanan_kb_pojok_baca.jpg",
        "urutan": 2,
    },
    {
        "slug": "taman-penitipan-anak",
        "nama": "Taman Penitipan Anak (TPA)",
        "kategori": Layanan.Kategori.PROGRAM,
        "rentang_usia": "Anak usia dini",
        "jadwal": "07.30–15.00 WIB",
        "ringkasan": "Layanan pengasuhan dan pendampingan anak usia dini di lingkungan sekolah.",
        "deskripsi": (
            "Program Taman Penitipan Anak (TPA) menyediakan pengasuhan dan pendampingan "
            "harian yang aman serta terpadu dengan lingkungan PAUD 'Aisyiyah Pabelan."
        ),
        "foto_aset": "layanan_reguler_fullday_gedung.jpg",
        "urutan": 3,
    },
    {
        "slug": "kelas-reguler",
        "nama": "Kelas Reguler",
        "kategori": Layanan.Kategori.KELAS,
        "rentang_usia": "KB & TK",
        "jadwal": "07.30–11.30 WIB",
        "ringkasan": "Pilihan jam belajar pagi hingga menjelang siang hari.",
        "deskripsi": (
            "Kelas Reguler berlangsung mulai pukul 07.30 hingga 11.30 WIB bagi peserta didik "
            "yang mengikuti kegiatan belajar harian di sekolah."
        ),
        "foto_aset": "layanan_reguler_fullday_gedung.jpg",
        "urutan": 4,
    },
    {
        "slug": "kelas-fullday",
        "nama": "Kelas Fullday",
        "kategori": Layanan.Kategori.KELAS,
        "rentang_usia": "KB & TK",
        "jadwal": "07.30–15.00 WIB",
        "ringkasan": "Pilihan jam belajar hingga sore hari, diikuti 10 siswa aktif.",
        "deskripsi": (
            "Kelas Fullday berlangsung mulai pukul 07.30 hingga 15.00 WIB untuk mendukung "
            "orang tua yang membutuhkan pendampingan belajar dan pengasuhan anak hingga sore "
            "hari. Saat ini kelas fullday diikuti oleh 10 siswa."
        ),
        "foto_aset": "layanan_reguler_fullday_gedung.jpg",
        "urutan": 5,
    },
    {
        "slug": "ekstrakurikuler-tapak-suci",
        "nama": "Tapak Suci",
        "kategori": Layanan.Kategori.EKSTRAKURIKULER,
        "rentang_usia": "Peserta didik PAUD 'Aisyiyah Pabelan",
        "jadwal": "Sesuai jadwal kegiatan sekolah",
        "ringkasan": "Kegiatan ekstrakurikuler bela diri Tapak Suci untuk melatih ketangkasan.",
        "deskripsi": (
            "Ekstrakurikuler Tapak Suci melatih gerak motorik kasar, kedisiplinan, dan "
            "kepercayaan diri peserta didik sesuai tahapan usia dini."
        ),
        "foto_aset": None,
        "urutan": 6,
    },
    {
        "slug": "ekstrakurikuler-tahfidz",
        "nama": "Tahfidz",
        "kategori": Layanan.Kategori.EKSTRAKURIKULER,
        "rentang_usia": "Peserta didik PAUD 'Aisyiyah Pabelan",
        "jadwal": "Sesuai jadwal kegiatan sekolah",
        "ringkasan": "Pembiasaan hafalan surat-surat pendek dan doa harian anak.",
        "deskripsi": (
            "Ekstrakurikuler Tahfidz membimbing peserta didik mengenal dan menghafal "
            "surat-surat pendek Al-Qur'an dengan metode yang ramah anak."
        ),
        "foto_aset": None,
        "urutan": 7,
    },
    {
        "slug": "ekstrakurikuler-drumband",
        "nama": "Drumband",
        "kategori": Layanan.Kategori.EKSTRAKURIKULER,
        "rentang_usia": "Peserta didik PAUD 'Aisyiyah Pabelan",
        "jadwal": "Sesuai jadwal kegiatan sekolah",
        "ringkasan": "Kegiatan ekstrakurikuler drumband untuk melatih irama dan kekompakan.",
        "deskripsi": (
            "Ekstrakurikuler Drumband mengembangkan kepekaan ritme, koordinasi gerak, serta "
            "kerja sama tim antarpeserta didik."
        ),
        "foto_aset": None,
        "urutan": 8,
    },
]

TAUTAN_TERKAIT_DATA = [
    {
        "nama": "Pimpinan Pusat 'Aisyiyah",
        "url": "https://aisyiyah.or.id/",
        "deskripsi": "Portal resmi Pimpinan Pusat 'Aisyiyah.",
        "urutan": 1,
    },
    {
        "nama": "Pimpinan Pusat Muhammadiyah",
        "url": "https://muhammadiyah.or.id/",
        "deskripsi": "Portal resmi Persyarikatan Muhammadiyah.",
        "urutan": 2,
    },
    {
        "nama": "Suara Muhammadiyah",
        "url": "https://suaramuhammadiyah.id/",
        "deskripsi": "Media resmi informasi dan dakwah Persyarikatan Muhammadiyah.",
        "urutan": 3,
    },
]


class Command(BaseCommand):
    help = "Mengisi data awal PAUD 'Aisyiyah Pabelan secara idempotent."

    def _attach_seed_image(self, instance, field_name: str, filename: str | None) -> bool:
        if not filename:
            return False

        source_path = SEED_ASSETS_DIR / filename
        if not source_path.is_file():
            self.stdout.write(
                self.style.WARNING(f"Aset foto tidak ditemukan, dilewati: {source_path.name}")
            )
            return False

        field_file = getattr(instance, field_name)
        if field_file and field_file.storage.exists(field_file.name):
            return False

        with source_path.open("rb") as image_file:
            field_file.save(filename, File(image_file), save=True)
        return True

    def _seed_profil(self):
        profil = Profil.objects.first()
        if profil is None:
            profil = Profil.objects.create(**PROFIL_DATA)
            status = "dibuat"
        else:
            for key, value in PROFIL_DATA.items():
                if value == "" and getattr(profil, key):
                    continue
                setattr(profil, key, value)
            profil.save()
            status = "diperbarui"

        self._attach_seed_image(profil, "foto_hero", "hero_gedung_depan.jpg")
        self.stdout.write(f"- Profil sekolah: {status} ({profil.nama})")

    def _seed_pengurus(self):
        created_count = 0
        for item in PENGURUS_DATA:
            _, created = Pengurus.objects.update_or_create(
                nama=item["nama"],
                jabatan=item["jabatan"],
                defaults={
                    "kategori": item["kategori"],
                    "periode": item["periode"],
                    "urutan": item["urutan"],
                    "aktif": True,
                },
            )
            if created:
                created_count += 1
        self.stdout.write(
            f"- Pengurus & Guru: {len(PENGURUS_DATA)} total ({created_count} baru)"
        )

    def _seed_layanan(self):
        created_count = 0
        for item in LAYANAN_DATA:
            layanan, created = Layanan.objects.update_or_create(
                slug=item["slug"],
                defaults={
                    "nama": item["nama"],
                    "kategori": item["kategori"],
                    "rentang_usia": item["rentang_usia"],
                    "jadwal": item["jadwal"],
                    "ringkasan": item["ringkasan"],
                    "deskripsi": item["deskripsi"],
                    "urutan": item["urutan"],
                    "aktif": True,
                },
            )
            self._attach_seed_image(layanan, "foto", item["foto_aset"])
            if created:
                created_count += 1
        self.stdout.write(f"- Layanan: {len(LAYANAN_DATA)} total ({created_count} baru)")

    def _seed_tautan(self):
        created_count = 0
        for item in TAUTAN_TERKAIT_DATA:
            _, created = TautanTerkait.objects.update_or_create(
                url=item["url"],
                defaults={
                    "nama": item["nama"],
                    "deskripsi": item["deskripsi"],
                    "urutan": item["urutan"],
                    "aktif": True,
                },
            )
            if created:
                created_count += 1
        self.stdout.write(
            f"- Tautan Terkait: {len(TAUTAN_TERKAIT_DATA)} total ({created_count} baru)"
        )

    def handle(self, *args, **options):
        self.stdout.write("Memulai seed data PAUD 'Aisyiyah Pabelan...")
        self._seed_profil()
        self._seed_pengurus()
        self._seed_layanan()
        self._seed_tautan()
        self.stdout.write(self.style.SUCCESS("Seed data selesai dengan aman (idempotent)."))