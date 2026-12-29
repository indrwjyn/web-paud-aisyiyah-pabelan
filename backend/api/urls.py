from django.urls import path

from .views import (
    AgendaDetailView,
    AgendaKelolaDetailView,
    AgendaKelolaListCreateView,
    AgendaListView,
    BeritaDetailView,
    api_root,
    BeritaKelolaDetailView,
    BeritaKelolaListCreateView,
    BeritaListView,
    KategoriBeritaListView,
    LayananDetailView,
    LayananListView,
    PengurusListView,
    PesanMasukCreateView,
    PesanMasukKelolaDetailView,
    PesanMasukKelolaListView,
    ProfilDetailView,
    TautanTerkaitListView,
)

urlpatterns = [
    path("", api_root, name="api-root"),
    path("profil/", ProfilDetailView.as_view(), name="profil-detail"),
    path("pengurus/", PengurusListView.as_view(), name="pengurus-list"),
    path("layanan/", LayananListView.as_view(), name="layanan-list"),
    path("layanan/<slug:slug>/", LayananDetailView.as_view(), name="layanan-detail"),
    path("berita/kategori/", KategoriBeritaListView.as_view(), name="berita-kategori-list"),
    path("berita/", BeritaListView.as_view(), name="berita-list"),
    path("berita/<slug:slug>/", BeritaDetailView.as_view(), name="berita-detail"),
    path("agenda/", AgendaListView.as_view(), name="agenda-list"),
    path("agenda/<slug:slug>/", AgendaDetailView.as_view(), name="agenda-detail"),
    path("tautan/", TautanTerkaitListView.as_view(), name="tautan-list"),
    path("pesan/", PesanMasukCreateView.as_view(), name="pesan-create"),
    # Endpoint kelola (khusus user is_staff)
    path(
        "kelola/berita/",
        BeritaKelolaListCreateView.as_view(),
        name="kelola-berita-list",
    ),
    path(
        "kelola/berita/<int:pk>/",
        BeritaKelolaDetailView.as_view(),
        name="kelola-berita-detail",
    ),
    path(
        "kelola/agenda/",
        AgendaKelolaListCreateView.as_view(),
        name="kelola-agenda-list",
    ),
    path(
        "kelola/agenda/<int:pk>/",
        AgendaKelolaDetailView.as_view(),
        name="kelola-agenda-detail",
    ),
    path(
        "kelola/pesan/",
        PesanMasukKelolaListView.as_view(),
        name="kelola-pesan-list",
    ),
    path(
        "kelola/pesan/<int:pk>/",
        PesanMasukKelolaDetailView.as_view(),
        name="kelola-pesan-detail",
    ),
]