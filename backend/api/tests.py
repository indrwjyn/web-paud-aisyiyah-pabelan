import tempfile
from datetime import timedelta
from io import BytesIO, StringIO

from django.contrib import admin
from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management import call_command
from django.test import override_settings
from django.urls import reverse
from django.utils import timezone
from PIL import Image
from rest_framework import status
from rest_framework.test import APITestCase

from .models import (
    Agenda,
    Berita,
    KategoriBerita,
    Layanan,
    Pengurus,
    PesanMasuk,
    Profil,
    TautanTerkait,
)


class HealthDanProfilAPITest(APITestCase):
    def test_health_check_mengembalikan_ok(self):
        response = self.client.get(reverse("api-health"))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.json()["status"], "ok")
        
    def test_profil_kosong_mengembalikan_404(self):
        response = self.client.get(reverse("profil-detail"))
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_profil_mengembalikan_data_dan_tolak_post(self):
        Profil.objects.create(
            nama="PAUD 'Aisyiyah Pabelan",
            nama_singkat="PAUD 'Aisyiyah Pabelan",
            organisasi_induk="'Aisyiyah Ranting Pabelan",
            jumlah_peserta_didik=20,
            jumlah_guru=3,
            jumlah_rombel=3,
        )

        get_res = self.client.get(reverse("profil-detail"))
        self.assertEqual(get_res.status_code, status.HTTP_200_OK)
        self.assertEqual(get_res.data["nama"], "PAUD 'Aisyiyah Pabelan")
        self.assertEqual(get_res.data["jumlah_peserta_didik"], 20)
        self.assertEqual(get_res.data["jumlah_guru"], 3)
        self.assertEqual(get_res.data["jumlah_rombel"], 3)

        post_res = self.client.post(reverse("profil-detail"), {"nama": "Ubah"})
        self.assertEqual(post_res.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)


class PengurusAPITest(APITestCase):
    def setUp(self):
        Pengurus.objects.create(
            nama="Erni Widaningrum, S.Pd",
            jabatan="Kepala Sekolah",
            kategori=Pengurus.Kategori.PENDIDIK,
            urutan=2,
            aktif=True,
        )
        Pengurus.objects.create(
            nama="Dra. Hj. Purwaningsih",
            jabatan="Ketua 'Aisyiyah Ranting Pabelan",
            kategori=Pengurus.Kategori.PENGURUS,
            urutan=1,
            aktif=True,
        )
        Pengurus.objects.create(
            nama="Pengurus Nonaktif",
            jabatan="Arsip Lama",
            kategori=Pengurus.Kategori.PENGURUS,
            urutan=3,
            aktif=False,
        )

    def test_daftar_pengurus_hanya_aktif_dan_terurut(self):
        response = self.client.get(reverse("pengurus-list"))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)
        self.assertEqual(response.data[0]["nama"], "Dra. Hj. Purwaningsih")
        self.assertEqual(response.data[1]["nama"], "Erni Widaningrum, S.Pd")

    def test_filter_kategori_dan_pencarian_pengurus(self):
        url = reverse("pengurus-list")
        res_kategori = self.client.get(url, {"kategori": "pendidik"})
        self.assertEqual(res_kategori.status_code, status.HTTP_200_OK)
        self.assertEqual(len(res_kategori.data), 1)
        self.assertEqual(res_kategori.data[0]["jabatan"], "Kepala Sekolah")

        res_search = self.client.get(url, {"search": "Purwaningsih"})
        self.assertEqual(res_search.status_code, status.HTTP_200_OK)
        self.assertEqual(len(res_search.data), 1)


class LayananAPITest(APITestCase):
    def setUp(self):
        self.tk = Layanan.objects.create(
            nama="Taman Kanak-Kanak (TK)",
            slug="taman-kanak-kanak",
            kategori=Layanan.Kategori.PROGRAM,
            urutan=1,
            aktif=True,
        )
        self.fullday = Layanan.objects.create(
            nama="Kelas Fullday",
            slug="kelas-fullday",
            kategori=Layanan.Kategori.KELAS,
            urutan=2,
            aktif=True,
        )
        self.nonaktif = Layanan.objects.create(
            nama="Program Arsip",
            slug="program-arsip",
            kategori=Layanan.Kategori.PROGRAM,
            urutan=3,
            aktif=False,
        )

    def test_daftar_layanan_aktif_dan_filter_kategori(self):
        url = reverse("layanan-list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

        res_kelas = self.client.get(url, {"kategori": "kelas"})
        self.assertEqual(res_kelas.status_code, status.HTTP_200_OK)
        self.assertEqual(len(res_kelas.data), 1)
        self.assertEqual(res_kelas.data[0]["slug"], "kelas-fullday")

    def test_detail_layanan_berdasarkan_slug(self):
        res_ok = self.client.get(
            reverse("layanan-detail", kwargs={"slug": self.tk.slug})
        )
        self.assertEqual(res_ok.status_code, status.HTTP_200_OK)
        self.assertEqual(res_ok.data["nama"], "Taman Kanak-Kanak (TK)")

        res_404 = self.client.get(
            reverse("layanan-detail", kwargs={"slug": self.nonaktif.slug})
        )
        self.assertEqual(res_404.status_code, status.HTTP_404_NOT_FOUND)


class TautanTerkaitAPITest(APITestCase):
    def test_daftar_tautan_hanya_aktif_dan_terurut(self):
        TautanTerkait.objects.create(
            nama="Muhammadiyah",
            url="https://muhammadiyah.or.id/",
            urutan=2,
            aktif=True,
        )
        TautanTerkait.objects.create(
            nama="'Aisyiyah",
            url="https://aisyiyah.or.id/",
            urutan=1,
            aktif=True,
        )
        TautanTerkait.objects.create(
            nama="Tautan Nonaktif",
            url="https://example.org/",
            urutan=3,
            aktif=False,
        )

        response = self.client.get(reverse("tautan-list"))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)
        self.assertEqual(response.data[0]["nama"], "'Aisyiyah")
        self.assertEqual(response.data[1]["nama"], "Muhammadiyah")


class PesanMasukAPITest(APITestCase):
    def setUp(self):
        cache.clear()
        self.url = reverse("pesan-create")
        self.valid_payload = {
            "nama": "Ibu Siti",
            "telepon": "081234567890",
            "subjek": "Informasi Pendaftaran",
            "pesan": "Assalamualaikum, mohon info jadwal pendaftaran TK tahun ini.",
        }

    def tearDown(self):
        cache.clear()

    def test_kirim_pesan_valid_berhasil(self):
        response = self.client.post(self.url, self.valid_payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(PesanMasuk.objects.count(), 1)
        pesan = PesanMasuk.objects.first()
        self.assertFalse(pesan.sudah_dibaca)

    def test_validasi_gagal_tanpa_kontak_atau_pesan_pendek(self):
        tanpa_kontak = {
            "nama": "Budi",
            "subjek": "Pertanyaan",
            "pesan": "Isi pesan ini sudah lebih dari sepuluh karakter.",
        }
        res_kontak = self.client.post(self.url, tanpa_kontak, format="json")
        self.assertEqual(res_kontak.status_code, status.HTTP_400_BAD_REQUEST)

        pesan_pendek = {
            "nama": "Budi",
            "email": "budi@example.com",
            "subjek": "Halo",
            "pesan": "Pendek",
        }
        res_pendek = self.client.post(self.url, pesan_pendek, format="json")
        self.assertEqual(res_pendek.status_code, status.HTTP_400_BAD_REQUEST)

    def test_get_pesan_publik_ditolak(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)

    def test_rate_limiting_pesan_publik(self):
        for i in range(5):
            payload = {**self.valid_payload, "subjek": f"Pesan ke-{i + 1}"}
            res = self.client.post(self.url, payload, format="json")
            self.assertEqual(res.status_code, status.HTTP_201_CREATED)

        res_ke_6 = self.client.post(self.url, self.valid_payload, format="json")
        self.assertEqual(res_ke_6.status_code, status.HTTP_429_TOO_MANY_REQUESTS)


class SeedDataCommandTest(APITestCase):
    def test_seed_data_idempotent(self):
        with tempfile.TemporaryDirectory() as temp_media:
            with override_settings(MEDIA_ROOT=temp_media):
                call_command("seed_data", stdout=StringIO())
                call_command("seed_data", stdout=StringIO())

        self.assertEqual(Profil.objects.count(), 1)
        self.assertEqual(Pengurus.objects.count(), 7)
        self.assertEqual(Layanan.objects.count(), 8)
        self.assertEqual(TautanTerkait.objects.count(), 3)

class BeritaAPITest(APITestCase):
    def setUp(self):
        self.now = timezone.now()
        self.list_url = reverse("berita-list")
        self.kategori, _ = KategoriBerita.objects.get_or_create(
            slug="pengumuman",
            defaults={"nama": "Pengumuman", "urutan": 2},
        )
        self.berita_terbit = []

        for i in range(1, 8):
            judul = f"Berita Karnaval {i}" if i == 1 else f"Berita Uji {i}"
            ringkasan = (
                "Ringkasan kegiatan parenting." if i == 2 else f"Ringkasan {i}"
            )
            isi = (
                "Isi lengkap tentang outing class."
                if i == 3
                else f"Isi lengkap {i}"
            )
            self.berita_terbit.append(
                Berita.objects.create(
                    judul=judul,
                    ringkasan=ringkasan,
                    isi=isi,
                    status="terbit",
                    kategori=self.kategori,
                    tanggal_terbit=self.now - timedelta(hours=i),
                )
            )

        self.draf = Berita.objects.create(
            judul="Berita Draf Rahasia",
            ringkasan="Ringkasan draf",
            isi="Isi draf",
            status="draf",
            tanggal_terbit=self.now - timedelta(hours=1),
        )
        self.masa_depan = Berita.objects.create(
            judul="Berita Masa Depan Terjadwal",
            ringkasan="Ringkasan jadwal nanti",
            isi="Isi nanti",
            status="terbit",
            tanggal_terbit=self.now + timedelta(days=2),
        )

    def test_manager_terbit_hanya_berita_publik(self):
        qs = Berita.objects.terbit()
        self.assertEqual(qs.count(), 7)
        self.assertNotIn(self.draf, qs)
        self.assertNotIn(self.masa_depan, qs)

    def test_daftar_berita_pagination_dan_field_ringkas(self):
        res_p1 = self.client.get(self.list_url)
        self.assertEqual(res_p1.status_code, status.HTTP_200_OK)
        self.assertEqual(res_p1.data["count"], 7)
        self.assertEqual(len(res_p1.data["results"]), 6)
        self.assertIsNotNone(res_p1.data["next"])
        self.assertEqual(res_p1.data["results"][0]["judul"], "Berita Karnaval 1")
        self.assertNotIn("isi", res_p1.data["results"][0])
        self.assertNotIn("status", res_p1.data["results"][0])

        res_p2 = self.client.get(self.list_url, {"page": 2})
        self.assertEqual(res_p2.status_code, status.HTTP_200_OK)
        self.assertEqual(len(res_p2.data["results"]), 1)
        self.assertIsNone(res_p2.data["next"])

    def test_pencarian_berita_dan_tidak_membocorkan_draf(self):
        res_judul = self.client.get(self.list_url, {"search": "Karnaval"})
        self.assertEqual(res_judul.status_code, status.HTTP_200_OK)
        self.assertEqual(res_judul.data["count"], 1)

        res_ringkasan = self.client.get(self.list_url, {"search": "parenting"})
        self.assertEqual(res_ringkasan.status_code, status.HTTP_200_OK)
        self.assertEqual(res_ringkasan.data["count"], 1)

        res_isi = self.client.get(self.list_url, {"search": "outing class"})
        self.assertEqual(res_isi.status_code, status.HTTP_200_OK)
        self.assertEqual(res_isi.data["count"], 1)

        res_draf = self.client.get(self.list_url, {"search": "Rahasia"})
        self.assertEqual(res_draf.status_code, status.HTTP_200_OK)
        self.assertEqual(res_draf.data["count"], 0)

        res_depan = self.client.get(self.list_url, {"search": "Terjadwal"})
        self.assertEqual(res_depan.status_code, status.HTTP_200_OK)
        self.assertEqual(res_depan.data["count"], 0)

    def test_detail_berita_berdasarkan_slug(self):
        res_ok = self.client.get(
            reverse("berita-detail", kwargs={"slug": self.berita_terbit[0].slug})
        )
        self.assertEqual(res_ok.status_code, status.HTTP_200_OK)
        self.assertEqual(res_ok.data["judul"], "Berita Karnaval 1")
        self.assertIn("isi", res_ok.data)
        self.assertNotIn("status", res_ok.data)

        res_draf = self.client.get(
            reverse("berita-detail", kwargs={"slug": self.draf.slug})
        )
        self.assertEqual(res_draf.status_code, status.HTTP_404_NOT_FOUND)

        res_depan = self.client.get(
            reverse("berita-detail", kwargs={"slug": self.masa_depan.slug})
        )
        self.assertEqual(res_depan.status_code, status.HTTP_404_NOT_FOUND)

    def test_filter_dan_endpoint_kategori_berita(self):
        response = self.client.get(self.list_url, {"kategori": "pengumuman"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 7)
        self.assertEqual(response.data["results"][0]["kategori"]["slug"], "pengumuman")

        kategori_response = self.client.get(reverse("berita-kategori-list"))
        self.assertEqual(kategori_response.status_code, status.HTTP_200_OK)
        self.assertIn(
            "Pengumuman",
            [item["nama"] for item in kategori_response.data],
        )

    def test_post_berita_publik_ditolak(self):
        response = self.client.post(self.list_url, {"judul": "Coba Tambah"})
        self.assertEqual(response.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)
class AgendaAPITest(APITestCase):
    def setUp(self):
        self.now = timezone.now()
        self.list_url = reverse("agenda-list")
        self.akan_datang_dekat = Agenda.objects.create(
            judul="Pertemuan Wali Murid",
            deskripsi="Pembahasan program semester.",
            lokasi="Aula PAUD",
            tanggal_mulai=self.now + timedelta(days=2),
            tanggal_selesai=self.now + timedelta(days=3),
            aktif=True,
        )
        self.sedang_berlangsung = Agenda.objects.create(
            judul="Lomba Anak",
            deskripsi="Kegiatan lomba mewarnai bersama.",
            lokasi="Halaman Sekolah",
            tanggal_mulai=self.now - timedelta(hours=1),
            tanggal_selesai=self.now + timedelta(hours=2),
            aktif=True,
        )
        self.akan_datang_tanpa_selesai = Agenda.objects.create(
            judul="Kunjungan Perpustakaan",
            deskripsi="Outing edukasi.",
            lokasi="Perpustakaan Daerah",
            tanggal_mulai=self.now + timedelta(days=5),
            aktif=True,
        )
        self.selesai_baru = Agenda.objects.create(
            judul="Pengajian Pagi",
            deskripsi="Pengajian rutin orang tua.",
            lokasi="Masjid Sekolah",
            tanggal_mulai=self.now - timedelta(days=2),
            tanggal_selesai=self.now - timedelta(days=1),
            aktif=True,
        )
        self.selesai_lama = Agenda.objects.create(
            judul="Parenting Awal Tahun",
            deskripsi="Seminar pola asuh.",
            lokasi="Ruang Kelas B",
            tanggal_mulai=self.now - timedelta(days=10),
            aktif=True,
        )
        self.nonaktif = Agenda.objects.create(
            judul="Agenda Nonaktif Rahasia",
            deskripsi="Tidak boleh tampil ke publik.",
            lokasi="Arsip",
            tanggal_mulai=self.now + timedelta(days=1),
            tanggal_selesai=self.now + timedelta(days=2),
            aktif=False,
        )

    def test_agenda_terdaftar_di_admin(self):
        self.assertIn(Agenda, admin.site._registry)

    def test_validasi_tanggal_selesai_sebelum_tanggal_mulai(self):
        agenda = Agenda(
            judul="Agenda Tanggal Salah",
            tanggal_mulai=self.now + timedelta(days=3),
            tanggal_selesai=self.now + timedelta(days=2),
        )
        with self.assertRaises(ValidationError):
            agenda.full_clean()

    def test_slug_otomatis_unik(self):
        pertama = Agenda.objects.create(
            judul="Rapat Orang Tua",
            tanggal_mulai=self.now + timedelta(days=3),
        )
        kedua = Agenda.objects.create(
            judul="Rapat Orang Tua",
            tanggal_mulai=self.now + timedelta(days=4),
        )
        self.assertEqual(pertama.slug, "rapat-orang-tua")
        self.assertEqual(kedua.slug, "rapat-orang-tua-1")

    def test_daftar_agenda_default_hanya_aktif(self):
        res = self.client.get(self.list_url)
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data["count"], 5)
        slugs = [item["slug"] for item in res.data["results"]]
        self.assertNotIn(self.nonaktif.slug, slugs)
        self.assertNotIn("aktif", res.data["results"][0])

    def test_filter_waktu_akan_datang_dan_urutan(self):
        res = self.client.get(self.list_url, {"waktu": "akan-datang"})
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data["count"], 3)
        self.assertEqual(res.data["results"][0]["slug"], self.sedang_berlangsung.slug)
        self.assertEqual(res.data["results"][1]["slug"], self.akan_datang_dekat.slug)
        self.assertEqual(res.data["results"][2]["slug"], self.akan_datang_tanpa_selesai.slug)

    def test_filter_waktu_selesai_dan_urutan(self):
        res = self.client.get(self.list_url, {"waktu": "selesai"})
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data["count"], 2)
        self.assertEqual(res.data["results"][0]["slug"], self.selesai_baru.slug)
        self.assertEqual(res.data["results"][1]["slug"], self.selesai_lama.slug)

    def test_filter_waktu_tidak_valid_mengembalikan_400(self):
        res = self.client.get(self.list_url, {"waktu": "minggu-ini"})
        self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("waktu", res.data)

    def test_pencarian_agenda_tidak_membocorkan_nonaktif(self):
        res_lokasi = self.client.get(self.list_url, {"search": "Aula"})
        self.assertEqual(res_lokasi.status_code, status.HTTP_200_OK)
        self.assertEqual(res_lokasi.data["count"], 1)

        res_desk = self.client.get(self.list_url, {"search": "mewarnai"})
        self.assertEqual(res_desk.status_code, status.HTTP_200_OK)
        self.assertEqual(res_desk.data["count"], 1)

        res_nonaktif = self.client.get(self.list_url, {"search": "Rahasia"})
        self.assertEqual(res_nonaktif.status_code, status.HTTP_200_OK)
        self.assertEqual(res_nonaktif.data["count"], 0)

    def test_detail_agenda_aktif_dan_nonaktif_404(self):
        res_ok = self.client.get(
            reverse("agenda-detail", kwargs={"slug": self.akan_datang_dekat.slug})
        )
        self.assertEqual(res_ok.status_code, status.HTTP_200_OK)
        self.assertEqual(res_ok.data["judul"], "Pertemuan Wali Murid")
        self.assertNotIn("aktif", res_ok.data)

        res_404 = self.client.get(
            reverse("agenda-detail", kwargs={"slug": self.nonaktif.slug})
        )
        self.assertEqual(res_404.status_code, status.HTTP_404_NOT_FOUND)

    def test_post_agenda_publik_ditolak(self):
        res = self.client.post(self.list_url, {"judul": "Coba Tambah"})
        self.assertEqual(res.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)


class AuthJWTAPITest(APITestCase):
    def setUp(self):
        user_model = get_user_model()
        self.password = "RahasiaUji123!"
        self.user = user_model.objects.create_user(
            username="staf_uji",
            password=self.password,
            is_staff=True,
        )
        self.token_url = reverse("token_obtain_pair")
        self.refresh_url = reverse("token-refresh")

    def test_login_jwt_berhasil_mengembalikan_access_dan_refresh(self):
        res = self.client.post(
            self.token_url,
            {"username": self.user.username, "password": self.password},
            format="json",
        )
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertIn("access", res.data)
        self.assertIn("refresh", res.data)

    def test_login_jwt_kredensial_salah_mengembalikan_401(self):
        res = self.client.post(
            self.token_url,
            {"username": self.user.username, "password": "salah"},
            format="json",
        )
        self.assertEqual(res.status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertIn("detail", res.data)

    def test_refresh_token_valid_mengembalikan_token_baru(self):
        res_login = self.client.post(
            self.token_url,
            {"username": self.user.username, "password": self.password},
            format="json",
        )
        refresh = res_login.data["refresh"]

        res_refresh = self.client.post(
            self.refresh_url,
            {"refresh": refresh},
            format="json",
        )
        self.assertEqual(res_refresh.status_code, status.HTTP_200_OK)
        self.assertIn("access", res_refresh.data)
        self.assertIn("refresh", res_refresh.data)

    def test_refresh_token_tidak_valid_mengembalikan_401(self):
        res = self.client.post(
            self.refresh_url,
            {"refresh": "token-tidak-valid"},
            format="json",
        )
        self.assertEqual(res.status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertIn("code", res.data)

    def test_bearer_token_tidak_valid_mengembalikan_401(self):
        res = self.client.get(reverse("agenda-list"), HTTP_AUTHORIZATION="Bearer token-rusak")
        self.assertEqual(res.status_code, status.HTTP_401_UNAUTHORIZED)


def buat_gambar_uji(nama: str = "uji.png") -> SimpleUploadedFile:
    buffer = BytesIO()
    Image.new("RGB", (20, 20), color=(0, 128, 128)).save(buffer, format="PNG")
    buffer.seek(0)
    return SimpleUploadedFile(nama, buffer.read(), content_type="image/png")


class KelolaAPITest(APITestCase):
    def setUp(self):
        self.now = timezone.now()
        user_model = get_user_model()
        self.password = "RahasiaUji123!"
        self.staff = user_model.objects.create_user(
            username="staf_kelola",
            password=self.password,
            is_staff=True,
        )
        self.biasa = user_model.objects.create_user(
            username="user_biasa",
            password=self.password,
            is_staff=False,
        )
        self.staff_header = self._ambil_header(self.staff.username, self.password)
        self.biasa_header = self._ambil_header(self.biasa.username, self.password)
        self.berita_url = reverse("kelola-berita-list")
        self.agenda_url = reverse("kelola-agenda-list")
        self.pesan_url = reverse("kelola-pesan-list")

    def _ambil_header(self, username: str, password: str) -> dict[str, str]:
        res = self.client.post(
            reverse("token_obtain_pair"),
            {"username": username, "password": password},
            format="json",
        )
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        return {"HTTP_AUTHORIZATION": f"Bearer {res.data['access']}"}

    def test_endpoint_kelola_tanpa_token_mengembalikan_401(self):
        for url in (self.berita_url, self.agenda_url, self.pesan_url):
            res = self.client.get(url)
            self.assertEqual(res.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_endpoint_kelola_user_non_staff_mengembalikan_403(self):
        for url in (self.berita_url, self.agenda_url, self.pesan_url):
            res = self.client.get(url, **self.biasa_header)
            self.assertEqual(res.status_code, status.HTTP_403_FORBIDDEN)

        res_post = self.client.post(
            self.berita_url,
            {"judul": "Coba", "isi": "Tidak boleh"},
            format="json",
            **self.biasa_header,
        )
        self.assertEqual(res_post.status_code, status.HTTP_403_FORBIDDEN)

    def test_crud_berita_kelola_dengan_upload_gambar_multipart(self):
        with tempfile.TemporaryDirectory() as temp_media:
            with override_settings(MEDIA_ROOT=temp_media):
                res_create = self.client.post(
                    self.berita_url,
                    {
                        "judul": "Kegiatan Outing Class",
                        "ringkasan": "Ringkasan outing.",
                        "isi": "Isi lengkap outing class semester ganjil.",
                        "status": "draf",
                        "gambar": buat_gambar_uji("outing.png"),
                    },
                    format="multipart",
                    **self.staff_header,
                )
                self.assertEqual(res_create.status_code, status.HTTP_201_CREATED)
                berita_id = res_create.data["id"]
                self.assertEqual(res_create.data["slug"], "kegiatan-outing-class")
                self.assertEqual(res_create.data["status"], "draf")
                self.assertIsNotNone(res_create.data["gambar"])

                # Draf muncul di kelola, tetapi tidak tampil di endpoint publik
                res_kelola = self.client.get(
                    self.berita_url, {"status": "draf"}, **self.staff_header
                )
                self.assertEqual(res_kelola.status_code, status.HTTP_200_OK)
                self.assertEqual(res_kelola.data["count"], 1)

                res_publik_awal = self.client.get(reverse("berita-list"))
                self.assertEqual(res_publik_awal.data["count"], 0)

                # Terbitkan lewat PATCH JSON tanpa mengunggah ulang gambar
                detail_url = reverse("kelola-berita-detail", kwargs={"pk": berita_id})
                res_patch = self.client.patch(
                    detail_url,
                    {"status": "terbit"},
                    format="json",
                    **self.staff_header,
                )
                self.assertEqual(res_patch.status_code, status.HTTP_200_OK)
                self.assertEqual(res_patch.data["status"], "terbit")

                res_publik_terbit = self.client.get(reverse("berita-list"))
                self.assertEqual(res_publik_terbit.data["count"], 1)

                res_delete = self.client.delete(detail_url, **self.staff_header)
                self.assertEqual(res_delete.status_code, status.HTTP_204_NO_CONTENT)
                self.assertEqual(Berita.objects.count(), 0)

    def test_upload_file_bukan_gambar_ditolak_400(self):
        file_teks = SimpleUploadedFile(
            "bukan.txt", b"bukan gambar", content_type="text/plain"
        )
        res = self.client.post(
            self.berita_url,
            {
                "judul": "Berita File Salah",
                "isi": "Isi uji validasi gambar.",
                "gambar": file_teks,
            },
            format="multipart",
            **self.staff_header,
        )
        self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("gambar", res.data)

    def test_crud_agenda_kelola_dan_validasi_tanggal(self):
        # Tanggal selesai lebih awal ditolak
        res_invalid = self.client.post(
            self.agenda_url,
            {
                "judul": "Agenda Salah",
                "tanggal_mulai": (self.now + timedelta(days=3)).isoformat(),
                "tanggal_selesai": (self.now + timedelta(days=2)).isoformat(),
            },
            format="json",
            **self.staff_header,
        )
        self.assertEqual(res_invalid.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("tanggal_selesai", res_invalid.data)

        # Tambah agenda nonaktif
        res_create = self.client.post(
            self.agenda_url,
            {
                "judul": "Rapat Awal Semester",
                "lokasi": "Aula Sekolah",
                "tanggal_mulai": (self.now + timedelta(days=2)).isoformat(),
                "tanggal_selesai": (self.now + timedelta(days=3)).isoformat(),
                "aktif": False,
            },
            format="json",
            **self.staff_header,
        )
        self.assertEqual(res_create.status_code, status.HTTP_201_CREATED)
        agenda_id = res_create.data["id"]

        res_filter = self.client.get(
            self.agenda_url, {"aktif": "false"}, **self.staff_header
        )
        self.assertEqual(res_filter.data["count"], 1)
        self.assertEqual(self.client.get(reverse("agenda-list")).data["count"], 0)

        # PATCH tanggal_mulai melewati tanggal_selesai yang tersimpan ditolak
        detail_url = reverse("kelola-agenda-detail", kwargs={"pk": agenda_id})
        res_patch_bad = self.client.patch(
            detail_url,
            {"tanggal_mulai": (self.now + timedelta(days=5)).isoformat()},
            format="json",
            **self.staff_header,
        )
        self.assertEqual(res_patch_bad.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("tanggal_selesai", res_patch_bad.data)

        # Aktifkan lalu hapus
        res_patch_ok = self.client.patch(
            detail_url, {"aktif": True}, format="json", **self.staff_header
        )
        self.assertEqual(res_patch_ok.status_code, status.HTTP_200_OK)
        self.assertEqual(self.client.get(reverse("agenda-list")).data["count"], 1)

        res_delete = self.client.delete(detail_url, **self.staff_header)
        self.assertEqual(res_delete.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Agenda.objects.count(), 0)

    def test_kelola_pesan_baca_ubah_status_dan_hapus(self):
        pesan = PesanMasuk.objects.create(
            nama="Ibu Rahma",
            telepon="081234567890",
            subjek="Tanya Biaya Masuk",
            pesan="Mohon informasi biaya pendaftaran tahun ajaran baru.",
        )
        detail_url = reverse("kelola-pesan-detail", kwargs={"pk": pesan.id})

        res_list = self.client.get(
            self.pesan_url, {"sudah_dibaca": "false"}, **self.staff_header
        )
        self.assertEqual(res_list.status_code, status.HTTP_200_OK)
        self.assertEqual(res_list.data["count"], 1)

        # POST dan PUT tidak diizinkan pada kelola pesan
        res_post = self.client.post(self.pesan_url, {}, format="json", **self.staff_header)
        self.assertEqual(res_post.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)
        res_put = self.client.put(detail_url, {}, format="json", **self.staff_header)
        self.assertEqual(res_put.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)

        # Hanya sudah_dibaca yang boleh berubah via PATCH
        res_patch = self.client.patch(
            detail_url,
            {"sudah_dibaca": True, "subjek": "Coba Ubah Subjek"},
            format="json",
            **self.staff_header,
        )
        self.assertEqual(res_patch.status_code, status.HTTP_200_OK)
        self.assertTrue(res_patch.data["sudah_dibaca"])
        self.assertEqual(res_patch.data["subjek"], "Tanya Biaya Masuk")

        res_delete = self.client.delete(detail_url, **self.staff_header)
        self.assertEqual(res_delete.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(PesanMasuk.objects.count(), 0)

class OpenAPISchemaTest(APITestCase):
    def test_validasi_skema_openapi_tanpa_warning(self):
        stdout = StringIO()
        stderr = StringIO()
        call_command(
            "spectacular",
            validate=True,
            fail_on_warn=True,
            stdout=stdout,
            stderr=stderr,
        )
        output = stdout.getvalue()
        self.assertIn("openapi:", output)
        self.assertIn("/api/kelola/berita/", output)
        self.assertEqual(stderr.getvalue(), "")

    def test_endpoint_schema_memuat_route_dan_tag_utama(self):
        res = self.client.get(reverse("schema"))
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        schema_text = res.content.decode("utf-8")
        for jalur in (
            "/api/profil/",
            "/api/berita/",
            "/api/agenda/",
            "/api/kelola/berita/",
            "/api/kelola/agenda/",
            "/api/kelola/pesan/",
            "/api/auth/token/",
        ):
            self.assertIn(jalur, schema_text)
        for tag in (
            "Publik",
            "Berita",
            "Agenda",
            "Kelola Berita",
            "Kelola Agenda",
            "Kelola Pesan",
        ):
            self.assertIn(tag, schema_text)
        self.assertIn("bearer", schema_text)

    def test_endpoint_swagger_ui_dapat_diakses(self):
        res = self.client.get(reverse("swagger-ui"))
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        html = res.content.decode("utf-8")
        self.assertIn("swagger-ui", html.lower())