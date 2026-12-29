from rest_framework import serializers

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

class KategoriBeritaSerializer(serializers.ModelSerializer):
    class Meta:
        model = KategoriBerita
        fields = ("id", "nama", "slug", "urutan")


class BeritaListSerializer(serializers.ModelSerializer):
    kategori = KategoriBeritaSerializer(read_only=True)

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
            "kategori",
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

class BeritaKelolaSerializer(serializers.ModelSerializer):
    """Serializer CRUD berita untuk pengurus (mendukung upload gambar dan draf)."""

    status_label = serializers.CharField(source="get_status_display", read_only=True)

    class Meta:
        model = Berita
        fields = (
            "id",
            "judul",
            "slug",
            "ringkasan",
            "isi",
            "gambar",
            "status",
            "status_label",
            "tanggal_terbit",
            "dibuat_pada",
            "diperbarui_pada",
        )
        read_only_fields = ("id", "dibuat_pada", "diperbarui_pada")


class AgendaKelolaSerializer(serializers.ModelSerializer):
    """Serializer CRUD agenda untuk pengurus (termasuk status aktif)."""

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
            "aktif",
            "dibuat_pada",
            "diperbarui_pada",
        )
        read_only_fields = ("id", "dibuat_pada", "diperbarui_pada")

    def validate(self, attrs):
        tanggal_mulai = attrs.get(
            "tanggal_mulai", getattr(self.instance, "tanggal_mulai", None)
        )
        tanggal_selesai = attrs.get(
            "tanggal_selesai", getattr(self.instance, "tanggal_selesai", None)
        )
        if tanggal_mulai and tanggal_selesai and tanggal_selesai < tanggal_mulai:
            raise serializers.ValidationError(
                {
                    "tanggal_selesai": (
                        "Tanggal selesai tidak boleh lebih awal dari tanggal mulai."
                    )
                }
            )
        return attrs


class PesanMasukKelolaSerializer(serializers.ModelSerializer):
    """Serializer kelola pesan masuk (hanya status sudah_dibaca yang dapat diubah)."""

    class Meta:
        model = PesanMasuk
        fields = (
            "id",
            "nama",
            "email",
            "telepon",
            "subjek",
            "pesan",
            "sudah_dibaca",
            "dibuat_pada",
        )
        read_only_fields = (
            "id",
            "nama",
            "email",
            "telepon",
            "subjek",
            "pesan",
            "dibuat_pada",
        )