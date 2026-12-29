from django.contrib import admin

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

admin.site.site_header = "Admin Website PAUD 'Aisyiyah Pabelan"
admin.site.site_title = "Admin PAUD 'Aisyiyah Pabelan"
admin.site.index_title = "Pengelolaan Konten Website"


@admin.register(Profil)
class ProfilAdmin(admin.ModelAdmin):
    list_display = (
        "nama",
        "organisasi_induk",
        "jumlah_peserta_didik",
        "jumlah_guru",
        "jumlah_rombel",
        "diperbarui_pada",
    )
    readonly_fields = ("diperbarui_pada",)
    fieldsets = (
        (
            "Identitas Sekolah",
            {
                "fields": (
                    "nama",
                    "nama_singkat",
                    "tagline",
                    "organisasi_induk",
                    "foto_hero",
                )
            },
        ),
        (
            "Profil, Sejarah & Visi Misi",
            {
                "fields": (
                    "tentang",
                    "sejarah",
                    "visi",
                    "misi",
                    "tujuan",
                )
            },
        ),
        (
            "Kontak & Operasional",
            {
                "fields": (
                    "alamat",
                    "telepon",
                    "email",
                    "jam_operasional",
                )
            },
        ),
        (
            "Angka Penting Beranda",
            {
                "fields": (
                    "jumlah_peserta_didik",
                    "jumlah_guru",
                    "jumlah_rombel",
                    "diperbarui_pada",
                )
            },
        ),
    )

    def has_add_permission(self, request):
        # Jaga agar data profil sekolah selalu hanya 1 baris
        return not Profil.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(Pengurus)
class PengurusAdmin(admin.ModelAdmin):
    list_display = ("nama", "jabatan", "kategori", "periode", "urutan", "aktif")
    list_filter = ("kategori", "aktif")
    list_editable = ("urutan", "aktif")
    search_fields = ("nama", "jabatan", "periode")
    ordering = ("urutan", "id")


@admin.register(Layanan)
class LayananAdmin(admin.ModelAdmin):
    list_display = ("nama", "kategori", "rentang_usia", "jadwal", "urutan", "aktif")
    list_filter = ("kategori", "aktif")
    list_editable = ("urutan", "aktif")
    search_fields = ("nama", "ringkasan", "deskripsi")
    prepopulated_fields = {"slug": ("nama",)}
    ordering = ("urutan", "id")


@admin.register(TautanTerkait)
class TautanTerkaitAdmin(admin.ModelAdmin):
    list_display = ("nama", "url", "urutan", "aktif")
    list_filter = ("aktif",)
    list_editable = ("urutan", "aktif")
    search_fields = ("nama", "url", "deskripsi")
    ordering = ("urutan", "id")


@admin.register(PesanMasuk)
class PesanMasukAdmin(admin.ModelAdmin):
    list_display = ("nama", "subjek", "telepon", "email", "sudah_dibaca", "dibuat_pada")
    list_filter = ("sudah_dibaca", "dibuat_pada")
    search_fields = ("nama", "email", "telepon", "subjek", "pesan")
    readonly_fields = ("nama", "email", "telepon", "subjek", "pesan", "dibuat_pada")
    actions = ("tandai_sudah_dibaca", "tandai_belum_dibaca")
    ordering = ("-dibuat_pada",)

    def has_add_permission(self, request):
        # Pesan masuk hanya berasal dari formulir kontak publik
        return False

    @admin.action(description="Tandai pesan terpilih sebagai sudah dibaca")
    def tandai_sudah_dibaca(self, request, queryset):
        queryset.update(sudah_dibaca=True)

    @admin.action(description="Tandai pesan terpilih sebagai belum dibaca")
    def tandai_belum_dibaca(self, request, queryset):
        queryset.update(sudah_dibaca=False)

@admin.register(KategoriBerita)
class KategoriBeritaAdmin(admin.ModelAdmin):
    list_display = ("nama", "slug", "urutan", "aktif")
    list_filter = ("aktif",)
    list_editable = ("urutan", "aktif")
    search_fields = ("nama", "slug")
    prepopulated_fields = {"slug": ("nama",)}
    ordering = ("urutan", "id")


@admin.register(Berita)
class BeritaAdmin(admin.ModelAdmin):
    list_display = ("judul", "kategori", "status", "tanggal_terbit")
    list_filter = ("kategori", "status", "tanggal_terbit")
    list_editable = ("status",)
    search_fields = ("judul", "ringkasan", "isi")
    prepopulated_fields = {"slug": ("judul",)}
    date_hierarchy = "tanggal_terbit"
    ordering = ("-tanggal_terbit", "-id")
    actions = ("jadikan_terbit", "jadikan_draf")

    @admin.action(description="Tandai berita terpilih sebagai terbit")
    def jadikan_terbit(self, request, queryset):
        queryset.update(status="terbit")

    @admin.action(description="Tandai berita terpilih sebagai draf")
    def jadikan_draf(self, request, queryset):
        queryset.update(status="draf")

@admin.register(Agenda)
class AgendaAdmin(admin.ModelAdmin):
    list_display = ("judul", "tanggal_mulai", "tanggal_selesai", "lokasi", "aktif")
    list_filter = ("aktif", "tanggal_mulai")
    list_editable = ("aktif",)
    search_fields = ("judul", "deskripsi", "lokasi")
    prepopulated_fields = {"slug": ("judul",)}
    date_hierarchy = "tanggal_mulai"
    readonly_fields = ("dibuat_pada", "diperbarui_pada")
    ordering = ("-tanggal_mulai", "-id")
    actions = ("jadikan_aktif", "jadikan_nonaktif")

    @admin.action(description="Tandai agenda terpilih sebagai aktif")
    def jadikan_aktif(self, request, queryset):
        queryset.update(aktif=True)

    @admin.action(description="Tandai agenda terpilih sebagai nonaktif")
    def jadikan_nonaktif(self, request, queryset):
        queryset.update(aktif=False)