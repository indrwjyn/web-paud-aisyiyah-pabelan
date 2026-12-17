import tempfile
from datetime import timedelta
from io import StringIO

from django.core.cache import cache
from django.core.management import call_command
from django.test import override_settings
from django.urls import reverse
from django.utils import timezone
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Berita, Layanan, Pengurus, PesanMasuk, Profil, TautanTerkait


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

    def test_post_berita_publik_ditolak(self):
        response = self.client.post(self.list_url, {"judul": "Coba Tambah"})
        self.assertEqual(response.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)