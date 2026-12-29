from django.http import Http404, JsonResponse
from rest_framework import filters, generics, permissions
from rest_framework.pagination import PageNumberPagination

from .models import Berita, Layanan, Pengurus, PesanMasuk, Profil, TautanTerkait


def api_root(_request):
    return JsonResponse(
        {
            "service": "paud-aisyiyah-pabelan-api",
            "docs": "/api/docs/",
            "schema": "/api/schema/",
            "health": "/api/health/",
        }
    )


from django.http import Http404
from drf_spectacular.types import OpenApiTypes
from drf_spectacular.utils import OpenApiParameter, extend_schema, extend_schema_view
from rest_framework import filters, generics, parsers, permissions
from rest_framework.exceptions import ValidationError
from rest_framework.pagination import PageNumberPagination

from .models import Agenda, Berita, KategoriBerita, Layanan, Pengurus, PesanMasuk, Profil, TautanTerkait
from .serializers import (
    AgendaKelolaSerializer,
    AgendaSerializer,
    BeritaDetailSerializer,
    BeritaKelolaSerializer,
    BeritaListSerializer,
    KategoriBeritaSerializer,
    LayananSerializer,
    PengurusSerializer,
    PesanMasukCreateSerializer,
    PesanMasukKelolaSerializer,
    ProfilSerializer,
    TautanTerkaitSerializer,
)


@extend_schema(tags=["Publik"], summary="Ambil profil sekolah")
class ProfilDetailView(generics.RetrieveAPIView):
    """Mengembalikan profil tunggal PAUD 'Aisyiyah Pabelan."""

    serializer_class = ProfilSerializer
    permission_classes = [permissions.AllowAny]

    def get_object(self):
        profil = Profil.objects.first()
        if profil is None:
            raise Http404("Data profil sekolah belum tersedia.")
        return profil


@extend_schema(tags=["Publik"], summary="Daftar pengurus dan pendidik aktif")
class PengurusListView(generics.ListAPIView):
    """Daftar pengurus penyelenggara dan pendidik aktif (mendukung filter kategori)."""

    serializer_class = PengurusSerializer
    permission_classes = [permissions.AllowAny]
    pagination_class = None
    filterset_fields = ["kategori"]
    search_fields = ["nama", "jabatan"]

    def get_queryset(self):
        return Pengurus.objects.filter(aktif=True)


@extend_schema(
    tags=["Publik"],
    summary="Daftar layanan, kelas, dan ekstrakurikuler",
)
class LayananListView(generics.ListAPIView):
    """Daftar program pendidikan, pilihan kelas, dan ekstrakurikuler aktif."""

    serializer_class = LayananSerializer
    permission_classes = [permissions.AllowAny]
    pagination_class = None
    filterset_fields = ["kategori"]
    search_fields = ["nama", "ringkasan", "deskripsi"]

    def get_queryset(self):
        return Layanan.objects.filter(aktif=True)


@extend_schema(tags=["Publik"], summary="Detail layanan berdasarkan slug")
class LayananDetailView(generics.RetrieveAPIView):
    """Detail satu layanan berdasarkan slug."""

    serializer_class = LayananSerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = "slug"

    def get_queryset(self):
        return Layanan.objects.filter(aktif=True)


@extend_schema(tags=["Publik"], summary="Daftar tautan resmi terkait")
class TautanTerkaitListView(generics.ListAPIView):
    """Daftar tautan resmi terkait yang aktif."""

    serializer_class = TautanTerkaitSerializer
    permission_classes = [permissions.AllowAny]
    pagination_class = None

    def get_queryset(self):
        return TautanTerkait.objects.filter(aktif=True)


@extend_schema(
    tags=["Publik"],
    summary="Kirim pesan kontak publik",
    description="Dibatasi laju 5 pesan per jam per klien (429 jika melebihi).",
)
class PesanMasukCreateView(generics.CreateAPIView):
    """Endpoint publik kirim pesan kontak dengan batas laju (5/jam per klien)."""

    queryset = PesanMasuk.objects.all()
    serializer_class = PesanMasukCreateSerializer
    permission_classes = [permissions.AllowAny]
    throttle_scope = "pesan_publik"


class BeritaPagination(PageNumberPagination):
    """Pagination khusus daftar berita: 6 berita per halaman."""

    page_size = 6


@extend_schema(tags=["Berita"], summary="Daftar berita publik terbit")
class BeritaListView(generics.ListAPIView):
    """Daftar berita publik yang sudah terbit (pagination 6 & pencarian)."""

    serializer_class = BeritaListSerializer
    permission_classes = [permissions.AllowAny]
    pagination_class = BeritaPagination
    filter_backends = [filters.SearchFilter]
    search_fields = ["judul", "ringkasan", "isi"]

    def get_queryset(self):
        queryset = Berita.objects.terbit().select_related("kategori")
        kategori = self.request.query_params.get("kategori", "").strip().lower()
        if kategori:
            queryset = queryset.filter(kategori__slug=kategori, kategori__aktif=True)
        return queryset


@extend_schema(tags=["Berita"], summary="Daftar kategori berita aktif")
class KategoriBeritaListView(generics.ListAPIView):
    serializer_class = KategoriBeritaSerializer
    permission_classes = [permissions.AllowAny]
    pagination_class = None

    def get_queryset(self):
        return KategoriBerita.objects.filter(aktif=True)


@extend_schema(tags=["Berita"], summary="Detail berita publik berdasarkan slug")
class BeritaDetailView(generics.RetrieveAPIView):
    """Detail satu berita publik berdasarkan slug (404 untuk draf/masa depan)."""

    serializer_class = BeritaDetailSerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = "slug"

    def get_queryset(self):
        return Berita.objects.terbit()


@extend_schema(
    tags=["Agenda"],
    summary="Daftar agenda aktif",
    parameters=[
        OpenApiParameter(
            name="waktu",
            type=OpenApiTypes.STR,
            location=OpenApiParameter.QUERY,
            required=False,
            enum=["akan-datang", "selesai"],
            description=(
                "Saring agenda aktif berdasarkan waktu: "
                "'akan-datang' atau 'selesai'."
            ),
        )
    ],
)
class AgendaListView(generics.ListAPIView):
    """Daftar agenda aktif (mendukung filter ?waktu=akan-datang|selesai & pencarian)."""

    serializer_class = AgendaSerializer
    permission_classes = [permissions.AllowAny]
    filter_backends = [filters.SearchFilter]
    search_fields = ["judul", "deskripsi", "lokasi"]

    def get_queryset(self):
        waktu = self.request.query_params.get("waktu", "").strip().lower()
        if not waktu:
            return Agenda.objects.aktif()
        if waktu == "akan-datang":
            return Agenda.objects.akan_datang()
        if waktu == "selesai":
            return Agenda.objects.selesai()
        raise ValidationError(
            {
                "waktu": (
                    "Parameter waktu tidak valid. "
                    "Gunakan 'akan-datang' atau 'selesai'."
                )
            }
        )


@extend_schema(tags=["Agenda"], summary="Detail agenda aktif berdasarkan slug")
class AgendaDetailView(generics.RetrieveAPIView):
    """Detail satu agenda aktif berdasarkan slug."""

    serializer_class = AgendaSerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = "slug"

    def get_queryset(self):
        return Agenda.objects.aktif()


@extend_schema_view(
    get=extend_schema(
        tags=["Kelola Berita"],
        summary="Daftar semua berita (staff)",
        description=(
            "Termasuk draf dan terjadwal. Memerlukan JWT user is_staff "
            "(401 tanpa token, 403 non-staff)."
        ),
    ),
    post=extend_schema(
        tags=["Kelola Berita"],
        summary="Tambah berita baru (staff)",
        description=(
            "Mendukung multipart/form-data untuk upload gambar. "
            "Memerlukan JWT user is_staff (401/403)."
        ),
    ),
)
class BeritaKelolaListCreateView(generics.ListCreateAPIView):
    """Daftar semua berita (termasuk draf/terjadwal) dan tambah berita baru (staff)."""

    queryset = Berita.objects.all()
    serializer_class = BeritaKelolaSerializer
    permission_classes = [permissions.IsAdminUser]
    parser_classes = [parsers.MultiPartParser, parsers.FormParser, parsers.JSONParser]
    filterset_fields = ["status"]
    search_fields = ["judul", "ringkasan", "isi"]
    ordering_fields = ["tanggal_terbit", "dibuat_pada", "diperbarui_pada", "judul"]
    ordering = ["-tanggal_terbit", "-id"]


@extend_schema_view(
    get=extend_schema(
        tags=["Kelola Berita"],
        summary="Detail berita berdasarkan ID (staff)",
    ),
    put=extend_schema(
        tags=["Kelola Berita"],
        summary="Ganti seluruh data berita (staff)",
    ),
    patch=extend_schema(
        tags=["Kelola Berita"],
        summary="Perbarui sebagian data berita (staff)",
    ),
    delete=extend_schema(
        tags=["Kelola Berita"],
        summary="Hapus berita (staff)",
    ),
)
class BeritaKelolaDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Detail, ubah, dan hapus berita berdasarkan ID (khusus staff)."""

    queryset = Berita.objects.all()
    serializer_class = BeritaKelolaSerializer
    permission_classes = [permissions.IsAdminUser]
    parser_classes = [parsers.MultiPartParser, parsers.FormParser, parsers.JSONParser]


@extend_schema_view(
    get=extend_schema(
        tags=["Kelola Agenda"],
        summary="Daftar semua agenda (staff)",
        description="Termasuk agenda nonaktif. Memerlukan JWT user is_staff.",
    ),
    post=extend_schema(
        tags=["Kelola Agenda"],
        summary="Tambah agenda baru (staff)",
        description=(
            "Tanggal selesai tidak boleh lebih awal dari tanggal mulai. "
            "Memerlukan JWT user is_staff."
        ),
    ),
)
class AgendaKelolaListCreateView(generics.ListCreateAPIView):
    """Daftar semua agenda (termasuk nonaktif) dan tambah agenda baru (staff)."""

    queryset = Agenda.objects.all()
    serializer_class = AgendaKelolaSerializer
    permission_classes = [permissions.IsAdminUser]
    filterset_fields = ["aktif"]
    search_fields = ["judul", "deskripsi", "lokasi"]
    ordering_fields = ["tanggal_mulai", "dibuat_pada", "diperbarui_pada", "judul"]
    ordering = ["-tanggal_mulai", "-id"]


@extend_schema_view(
    get=extend_schema(
        tags=["Kelola Agenda"],
        summary="Detail agenda berdasarkan ID (staff)",
    ),
    put=extend_schema(
        tags=["Kelola Agenda"],
        summary="Ganti seluruh data agenda (staff)",
    ),
    patch=extend_schema(
        tags=["Kelola Agenda"],
        summary="Perbarui sebagian data agenda (staff)",
    ),
    delete=extend_schema(
        tags=["Kelola Agenda"],
        summary="Hapus agenda (staff)",
    ),
)
class AgendaKelolaDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Detail, ubah, dan hapus agenda berdasarkan ID (khusus staff)."""

    queryset = Agenda.objects.all()
    serializer_class = AgendaKelolaSerializer
    permission_classes = [permissions.IsAdminUser]


@extend_schema(
    tags=["Kelola Pesan"],
    summary="Daftar pesan masuk (staff)",
    description="Filter sudah_dibaca & pencarian. Memerlukan JWT user is_staff.",
)
class PesanMasukKelolaListView(generics.ListAPIView):
    """Daftar pesan masuk masyarakat untuk pengurus (khusus staff)."""

    queryset = PesanMasuk.objects.all()
    serializer_class = PesanMasukKelolaSerializer
    permission_classes = [permissions.IsAdminUser]
    filterset_fields = ["sudah_dibaca"]
    search_fields = ["nama", "email", "telepon", "subjek", "pesan"]
    ordering_fields = ["dibuat_pada", "sudah_dibaca"]
    ordering = ["-dibuat_pada", "-id"]


@extend_schema_view(
    get=extend_schema(
        tags=["Kelola Pesan"],
        summary="Detail pesan masuk berdasarkan ID (staff)",
    ),
    patch=extend_schema(
        tags=["Kelola Pesan"],
        summary="Ubah status sudah_dibaca pesan masuk (staff)",
        description="Hanya field sudah_dibaca yang dapat diubah.",
    ),
    delete=extend_schema(
        tags=["Kelola Pesan"],
        summary="Hapus pesan masuk (staff)",
    ),
)
class PesanMasukKelolaDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Detail, tandai sudah dibaca (PATCH), dan hapus pesan masuk (khusus staff)."""

    queryset = PesanMasuk.objects.all()
    serializer_class = PesanMasukKelolaSerializer
    permission_classes = [permissions.IsAdminUser]
    http_method_names = ["get", "patch", "delete", "head", "options"]