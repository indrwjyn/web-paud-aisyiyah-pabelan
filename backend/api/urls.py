from django.urls import path

from .views import (
    BeritaDetailView,
    api_root,
    BeritaListView,
    LayananDetailView,
    LayananListView,
    PengurusListView,
    PesanMasukCreateView,
    ProfilDetailView,
    TautanTerkaitListView,
)

urlpatterns = [
    path("", api_root, name="api-root"),
    path("profil/", ProfilDetailView.as_view(), name="profil-detail"),
    path("pengurus/", PengurusListView.as_view(), name="pengurus-list"),
    path("layanan/", LayananListView.as_view(), name="layanan-list"),
    path("layanan/<slug:slug>/", LayananDetailView.as_view(), name="layanan-detail"),
    path("berita/", BeritaListView.as_view(), name="berita-list"),
    path("berita/<slug:slug>/", BeritaDetailView.as_view(), name="berita-detail"),
    path("tautan/", TautanTerkaitListView.as_view(), name="tautan-list"),
    path("pesan/", PesanMasukCreateView.as_view(), name="pesan-create"),
]