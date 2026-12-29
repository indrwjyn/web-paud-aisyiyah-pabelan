from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q
from django.utils import timezone
from django.utils.text import slugify

class Profil(models.Model):
    """Profil utama PAUD 'Aisyiyah Pabelan (hanya 1 baris, dijaga di admin)."""

    nama = models.CharField(max_length=200)
    nama_singkat = models.CharField(max_length=80)
    tagline = models.CharField(max_length=200, blank=True)
    organisasi_induk = models.CharField(
        max_length=150,
        blank=True,
        help_text="Contoh: 'Aisyiyah Ranting Pabelan",
    )
    tentang = models.TextField(blank=True)
    sejarah = models.TextField(blank=True)
    visi = models.TextField(blank=True)
    misi = models.TextField(blank=True)
    tujuan = models.TextField(blank=True)

    alamat = models.TextField(blank=True)
    telepon = models.CharField(max_length=100, blank=True)
    email = models.EmailField(blank=True)
    jam_operasional = models.CharField(max_length=200, blank=True)

    # 3 angka penting di halaman Beranda
    jumlah_peserta_didik = models.PositiveIntegerField(default=0)
    jumlah_guru = models.PositiveIntegerField(default=0)
    jumlah_rombel = models.PositiveIntegerField(default=0)

    foto_hero = models.ImageField(upload_to="profil/", blank=True, null=True)
    diperbarui_pada = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Profil Sekolah"
        verbose_name_plural = "Profil Sekolah"

    def __str__(self) -> str:
        return self.nama


class Pengurus(models.Model):
    """Daftar pengurus penyelenggara serta pendidik & tenaga kependidikan aktif."""

    class Kategori(models.TextChoices):
        PENGURUS = "pengurus", "Pengurus & Penyelenggara"
        PENDIDIK = "pendidik", "Pendidik & Tenaga Kependidikan"

    nama = models.CharField(max_length=150)
    jabatan = models.CharField(max_length=150)
    kategori = models.CharField(
        max_length=20,
        choices=Kategori.choices,
        default=Kategori.PENDIDIK,
    )
    periode = models.CharField(
        max_length=100,
        blank=True,
        help_text="Contoh: 2022–2027 atau TMT 2016–Sekarang",
    )
    urutan = models.PositiveIntegerField(default=0)
    aktif = models.BooleanField(default=True)

    class Meta:
        ordering = ["urutan", "id"]
        verbose_name = "Pengurus & Guru"
        verbose_name_plural = "Pengurus & Guru"

    def __str__(self) -> str:
        return f"{self.nama} — {self.jabatan}"


class Layanan(models.Model):
    """Program pendidikan (TK, KB, TPA), pilihan kelas, dan ekstrakurikuler."""

    class Kategori(models.TextChoices):
        PROGRAM = "program", "Program Pendidikan"
        KELAS = "kelas", "Pilihan Kelas & Jam Belajar"
        EKSTRAKURIKULER = "ekstrakurikuler", "Ekstrakurikuler"

    nama = models.CharField(max_length=150)
    slug = models.SlugField(max_length=160, unique=True, blank=True)
    kategori = models.CharField(
        max_length=20,
        choices=Kategori.choices,
        default=Kategori.PROGRAM,
    )
    rentang_usia = models.CharField(
        max_length=100,
        blank=True,
        help_text="Contoh: Usia 4–5 tahun",
    )
    jadwal = models.CharField(
        max_length=150,
        blank=True,
        help_text="Contoh: 07.30–11.30 WIB",
    )
    ringkasan = models.CharField(max_length=300, blank=True)
    deskripsi = models.TextField(blank=True)
    foto = models.ImageField(upload_to="layanan/", blank=True, null=True)
    urutan = models.PositiveIntegerField(default=0)
    aktif = models.BooleanField(default=True)

    class Meta:
        ordering = ["urutan", "id"]
        verbose_name = "Layanan & Program"
        verbose_name_plural = "Layanan & Program"

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.nama) or "layanan"
            slug = base_slug
            counter = 1
            while Layanan.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return self.nama


class TautanTerkait(models.Model):
    """Tautan resmi terkait (Muhammadiyah, 'Aisyiyah, Dapodik, dsb.)."""

    nama = models.CharField(max_length=150)
    url = models.URLField()
    deskripsi = models.CharField(max_length=255, blank=True)
    urutan = models.PositiveIntegerField(default=0)
    aktif = models.BooleanField(default=True)

    class Meta:
        ordering = ["urutan", "id"]
        verbose_name = "Tautan Terkait"
        verbose_name_plural = "Tautan Terkait"

    def __str__(self) -> str:
        return self.nama


class PesanMasuk(models.Model):
    """Pesan dari masyarakat melalui formulir kontak publik."""

    nama = models.CharField(max_length=120)
    email = models.EmailField(blank=True)
    telepon = models.CharField(max_length=30, blank=True)
    subjek = models.CharField(max_length=180)
    pesan = models.TextField()
    sudah_dibaca = models.BooleanField(default=False)
    dibuat_pada = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-dibuat_pada"]
        verbose_name = "Pesan Masuk"
        verbose_name_plural = "Pesan Masuk"

    def __str__(self) -> str:
        return f"{self.nama}: {self.subjek}"

class KategoriBerita(models.Model):
    nama = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=140, unique=True)
    urutan = models.PositiveIntegerField(default=0)
    aktif = models.BooleanField(default=True)

    class Meta:
        ordering = ["urutan", "id"]
        verbose_name = "Kategori Berita"
        verbose_name_plural = "Kategori Berita"

    def __str__(self):
        return self.nama


class BeritaQuerySet(models.QuerySet):
    """QuerySet kustom untuk menyaring berita yang layak tayang publik."""

    def terbit(self):
        return self.filter(
            status=self.model.Status.TERBIT,
            tanggal_terbit__lte=timezone.now(),
        )


class BeritaManager(models.Manager):
    """Manager kustom Berita dengan metode .terbit()."""

    def get_queryset(self):
        return BeritaQuerySet(self.model, using=self._db)

    def terbit(self):
        return self.get_queryset().terbit()


class Berita(models.Model):
    """Berita dan dokumentasi kegiatan PAUD 'Aisyiyah Pabelan."""

    class Status(models.TextChoices):
        DRAF = "draf", "Draf"
        TERBIT = "terbit", "Terbit"

    judul = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    ringkasan = models.TextField(blank=True)
    isi = models.TextField()
    gambar = models.ImageField(upload_to="berita/", blank=True, null=True)
    kategori = models.ForeignKey(
        "KategoriBerita",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="berita",
    )
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.DRAF,
    )
    tanggal_terbit = models.DateTimeField(default=timezone.now)
    dibuat_pada = models.DateTimeField(auto_now_add=True)
    diperbarui_pada = models.DateTimeField(auto_now=True)

    objects = BeritaManager()

    class Meta:
        ordering = ["-tanggal_terbit", "-id"]
        verbose_name = "Berita"
        verbose_name_plural = "Berita"

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.judul) or "berita"
            slug = base_slug
            counter = 1
            while Berita.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return self.judul

class AgendaQuerySet(models.QuerySet):
    """QuerySet kustom untuk menyaring agenda aktif berdasarkan waktu."""

    def aktif(self):
        return self.filter(aktif=True)

    def akan_datang(self, sekarang=None):
        sekarang = sekarang or timezone.now()
        return (
            self.aktif()
            .filter(
                Q(tanggal_selesai__gte=sekarang)
                | Q(tanggal_selesai__isnull=True, tanggal_mulai__gte=sekarang)
            )
            .order_by("tanggal_mulai", "id")
        )

    def selesai(self, sekarang=None):
        sekarang = sekarang or timezone.now()
        return (
            self.aktif()
            .filter(
                Q(tanggal_selesai__lt=sekarang)
                | Q(tanggal_selesai__isnull=True, tanggal_mulai__lt=sekarang)
            )
            .order_by("-tanggal_mulai", "-id")
        )


class AgendaManager(models.Manager):
    """Manager kustom Agenda dengan metode aktif(), akan_datang(), dan selesai()."""

    def get_queryset(self):
        return AgendaQuerySet(self.model, using=self._db)

    def aktif(self):
        return self.get_queryset().aktif()

    def akan_datang(self, sekarang=None):
        return self.get_queryset().akan_datang(sekarang=sekarang)

    def selesai(self, sekarang=None):
        return self.get_queryset().selesai(sekarang=sekarang)


class Agenda(models.Model):
    """Jadwal dan agenda kegiatan PAUD 'Aisyiyah Pabelan."""

    judul = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    deskripsi = models.TextField(blank=True)
    lokasi = models.CharField(max_length=200, blank=True)
    tanggal_mulai = models.DateTimeField()
    tanggal_selesai = models.DateTimeField(null=True, blank=True)
    aktif = models.BooleanField(default=True)
    dibuat_pada = models.DateTimeField(auto_now_add=True)
    diperbarui_pada = models.DateTimeField(auto_now=True)

    objects = AgendaManager()

    class Meta:
        ordering = ["tanggal_mulai", "id"]
        verbose_name = "Agenda"
        verbose_name_plural = "Agenda"

    def clean(self):
        super().clean()
        if (
            self.tanggal_mulai
            and self.tanggal_selesai
            and self.tanggal_selesai < self.tanggal_mulai
        ):
            raise ValidationError(
                {
                    "tanggal_selesai": (
                        "Tanggal selesai tidak boleh lebih awal dari tanggal mulai."
                    )
                }
            )

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.judul) or "agenda"
            slug = base_slug
            counter = 1
            while Agenda.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return self.judul