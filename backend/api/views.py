from django.http import Http404
from drf_spectacular.types import OpenApiTypes
from drf_spectacular.utils import OpenApiParameter, extend_schema
from rest_framework import filters, generics, permissions
from rest_framework.exceptions import ValidationError
from rest_framework.pagination import PageNumberPagination

from .models import Agenda, Berita, Layanan, Pengurus, PesanMasuk, Profil, TautanTerkait
from .serializers import (
    AgendaSerializer,
    BeritaDetailSerializer,
    BeritaListSerializer,
    LayananSerializer,
    PengurusSerializer,
    PesanMasukCreateSerializer,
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