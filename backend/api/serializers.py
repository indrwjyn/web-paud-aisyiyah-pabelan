from rest_framework import serializers

from .models import Agenda, Berita, Layanan, Pengurus, PesanMasuk, Profil, TautanTerkait


class ProfilSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profil
        fields = (
            "id",
            "nama",
            "nama_singkat",
            "tagline",
            "organisasi_induk",
            "tentang",
            "sejarah",
            "visi",
            "misi",
            "tujuan",
            "alamat",
            "telepon",
            "email",
            "jam_operasional",
            "jumlah_peserta_didik",
            "jumlah_guru",
            "jumlah_rombel",
            "foto_hero",
            "diperbarui_pada",
        )


class PengurusSerializer(serializers.ModelSerializer):
    kategori_label = serializers.CharField(source="get_kategori_display", read_only=True)

    class Meta:
        model = Pengurus
        fields = (
            "id",
            "nama",
            "jabatan",
            "kategori",
            "kategori_label",
            "periode",
            "urutan",
        )


class LayananSerializer(serializers.ModelSerializer):
    kategori_label = serializers.CharField(source="get_kategori_display", read_only=True)

    class Meta:
        model = Layanan
        fields = (
            "id",
            "nama",
            "slug",
            "kategori",
            "kategori_label",
            "rentang_usia",
            "jadwal",
            "ringkasan",
            "deskripsi",
            "foto",
            "urutan",
        )


class TautanTerkaitSerializer(serializers.ModelSerializer):
    class Meta:
        model = TautanTerkait
        fields = (
            "id",
            "nama",
            "url",
            "deskripsi",
            "urutan",
        )


class PesanMasukCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = PesanMasuk
        fields = (
            "id",
            "nama",
            "email",
            "telepon",
            "subjek",
            "pesan",
            "dibuat_pada",
        )
        read_only_fields = ("id", "dibuat_pada")

    def validate_nama(self, value: str) -> str:
        cleaned = value.strip()
        if len(cleaned) < 2:
            raise serializers.ValidationError("Nama minimal terdiri dari 2 karakter.")
        return cleaned

    def validate_subjek(self, value: str) -> str:
        cleaned = value.strip()
        if len(cleaned) < 3:
            raise serializers.ValidationError("Subjek pesan minimal terdiri dari 3 karakter.")
        return cleaned

    def validate_pesan(self, value: str) -> str:
        cleaned = value.strip()
        if len(cleaned) < 10:
            raise serializers.ValidationError("Isi pesan minimal terdiri dari 10 karakter.")
        return cleaned

    def validate(self, attrs):
        email = attrs.get("email", "").strip()
        telepon = attrs.get("telepon", "").strip()
        attrs["email"] = email
        attrs["telepon"] = telepon
        if not email and not telepon:
            raise serializers.ValidationError(
                "Harap isi minimal salah satu kontak: alamat email atau nomor telepon."
            )
        return attrs

class BeritaListSerializer(serializers.ModelSerializer):
    """Serializer ringkas untuk daftar berita publik."""

    class Meta:
        model = Berita
        fields = (
            "id",
            "judul",
            "slug",
            "ringkasan",
            "gambar",
            "tanggal_terbit",
        )


class BeritaDetailSerializer(BeritaListSerializer):
    """Serializer lengkap untuk detail berita publik."""

    class Meta(BeritaListSerializer.Meta):
        fields = BeritaListSerializer.Meta.fields + (
            "isi",
            "dibuat_pada",
            "diperbarui_pada",
        )

class AgendaSerializer(serializers.ModelSerializer):
    """Serializer publik untuk daftar dan detail agenda kegiatan."""

    class Meta:
        model = Agenda
        fields = (
            "id",
            "judul",
            "slug",
            "deskripsi",
            "lokasi",
            "tanggal_mulai",
            "tanggal_selesai",
        )