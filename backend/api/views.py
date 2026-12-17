from django.http import Http404
from rest_framework import generics, permissions

from .models import Layanan, Pengurus, PesanMasuk, Profil, TautanTerkait
from .serializers import (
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