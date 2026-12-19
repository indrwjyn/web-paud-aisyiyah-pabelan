from django.urls import path

from .views import (
    AgendaDetailView,
    AgendaListView,
    BeritaDetailView,
    BeritaListView,
    LayananDetailView,
    LayananListView,
    PengurusListView,
    PesanMasukCreateView,
    ProfilDetailView,
    TautanTerkaitListView,
)

urlpatterns = [
    path("profil/", ProfilDetailView.as_view(), name="profil-detail"),
    path("pengurus/", PengurusListView.as_view(), name="pengurus-list"),
    path("layanan/", LayananListView.as_view(), name="layanan-list"),
    path("layanan/<slug:slug>/", LayananDetailView.as_view(), name="layanan-detail"),
    path("berita/", BeritaListView.as_view(), name="berita-list"),
    path("berita/<slug:slug>/", BeritaDetailView.as_view(), name="berita-detail"),
    path("agenda/", AgendaListView.as_view(), name="agenda-list"),
    path("agenda/<slug:slug>/", AgendaDetailView.as_view(), name="agenda-detail"),
    path("tautan/", TautanTerkaitListView.as_view(), name="tautan-list"),
    path("pesan/", PesanMasukCreateView.as_view(), name="pesan-create"),
]