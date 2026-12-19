from django.http import Http404
from drf_spectacular.types import OpenApiTypes
from drf_spectacular.utils import OpenApiParameter, extend_schema
from rest_framework import filters, generics, parsers, permissions
from rest_framework.exceptions import ValidationError
from rest_framework.pagination import PageNumberPagination

from .models import Agenda, Berita, Layanan, Pengurus, PesanMasuk, Profil, TautanTerkait
from .serializers import (
    AgendaKelolaSerializer,
    AgendaSerializer,
    BeritaDetailSerializer,
    BeritaKelolaSerializer,
    BeritaListSerializer,
    LayananSerializer,
    PengurusSerializer,
    PesanMasukCreateSerializer,
    PesanMasukKelolaSerializer,
    ProfilSerializer,
    TautanTerkaitSerializer,
)


class ProfilDetailView(generics.RetrieveAPIView):
    """Mengembalikan profil tunggal PAUD 'Aisyiyah Pabelan."""

    serializer_class = ProfilSerializer
    permission_classes = [permissions.AllowAny]

    def get_object(self):
        profil = Profil.objects.first()
        if profil is None:
            raise Http404("Data profil sekolah belum tersedia.")
        return profil


class PengurusListView(generics.ListAPIView):
    """Daftar pengurus penyelenggara dan pendidik aktif (mendukung filter kategori)."""

    serializer_class = PengurusSerializer
    permission_classes = [permissions.AllowAny]
    pagination_class = None
    filterset_fields = ["kategori"]
    search_fields = ["nama", "jabatan"]

    def get_queryset(self):
        return Pengurus.objects.filter(aktif=True)


class LayananListView(generics.ListAPIView):
    """Daftar program pendidikan, pilihan kelas, dan ekstrakurikuler aktif."""

    serializer_class = LayananSerializer
    permission_classes = [permissions.AllowAny]
    pagination_class = None
    filterset_fields = ["kategori"]
    search_fields = ["nama", "ringkasan", "deskripsi"]

    def get_queryset(self):
        return Layanan.objects.filter(aktif=True)


class LayananDetailView(generics.RetrieveAPIView):
    """Detail satu layanan berdasarkan slug."""

    serializer_class = LayananSerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = "slug"

    def get_queryset(self):
        return Layanan.objects.filter(aktif=True)


class TautanTerkaitListView(generics.ListAPIView):
    """Daftar tautan resmi terkait yang aktif."""

    serializer_class = TautanTerkaitSerializer
    permission_classes = [permissions.AllowAny]
    pagination_class = None

    def get_queryset(self):
        return TautanTerkait.objects.filter(aktif=True)


class PesanMasukCreateView(generics.CreateAPIView):
    """Endpoint publik kirim pesan kontak dengan batas laju (5/jam per klien)."""

    queryset = PesanMasuk.objects.all()
    serializer_class = PesanMasukCreateSerializer
    permission_classes = [permissions.AllowAny]
    throttle_scope = "pesan_publik"

class BeritaPagination(PageNumberPagination):
    """Pagination khusus daftar berita: 6 berita per halaman."""

    page_size = 6


class BeritaListView(generics.ListAPIView):
    """Daftar berita publik yang sudah terbit (pagination 6 & pencarian)."""

    serializer_class = BeritaListSerializer
    permission_classes = [permissions.AllowAny]
    pagination_class = BeritaPagination
    filter_backends = [filters.SearchFilter]
    search_fields = ["judul", "ringkasan", "isi"]

    def get_queryset(self):
        return Berita.objects.terbit()


class BeritaDetailView(generics.RetrieveAPIView):
    """Detail satu berita publik berdasarkan slug (404 untuk draf/masa depan)."""

    serializer_class = BeritaDetailSerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = "slug"

    def get_queryset(self):
        return Berita.objects.terbit()

@extend_schema(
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
    ]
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


class AgendaDetailView(generics.RetrieveAPIView):
    """Detail satu agenda aktif berdasarkan slug."""

    serializer_class = AgendaSerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = "slug"

    def get_queryset(self):
        return Agenda.objects.aktif()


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


class BeritaKelolaDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Detail, ubah, dan hapus berita berdasarkan ID (khusus staff)."""

    queryset = Berita.objects.all()
    serializer_class = BeritaKelolaSerializer
    permission_classes = [permissions.IsAdminUser]
    parser_classes = [parsers.MultiPartParser, parsers.FormParser, parsers.JSONParser]


class AgendaKelolaListCreateView(generics.ListCreateAPIView):
    """Daftar semua agenda (termasuk nonaktif) dan tambah agenda baru (staff)."""

    queryset = Agenda.objects.all()
    serializer_class = AgendaKelolaSerializer
    permission_classes = [permissions.IsAdminUser]
    filterset_fields = ["aktif"]
    search_fields = ["judul", "deskripsi", "lokasi"]
    ordering_fields = ["tanggal_mulai", "dibuat_pada", "diperbarui_pada", "judul"]
    ordering = ["-tanggal_mulai", "-id"]


class AgendaKelolaDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Detail, ubah, dan hapus agenda berdasarkan ID (khusus staff)."""

    queryset = Agenda.objects.all()
    serializer_class = AgendaKelolaSerializer
    permission_classes = [permissions.IsAdminUser]


class PesanMasukKelolaListView(generics.ListAPIView):
    """Daftar pesan masuk masyarakat untuk pengurus (khusus staff)."""

    queryset = PesanMasuk.objects.all()
    serializer_class = PesanMasukKelolaSerializer
    permission_classes = [permissions.IsAdminUser]
    filterset_fields = ["sudah_dibaca"]
    search_fields = ["nama", "email", "telepon", "subjek", "pesan"]
    ordering_fields = ["dibuat_pada", "sudah_dibaca"]
    ordering = ["-dibuat_pada", "-id"]


class PesanMasukKelolaDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Detail, tandai sudah dibaca (PATCH), dan hapus pesan masuk (khusus staff)."""

    queryset = PesanMasuk.objects.all()
    serializer_class = PesanMasukKelolaSerializer
    permission_classes = [permissions.IsAdminUser]
    http_method_names = ["get", "patch", "delete", "head", "options"]