from django.urls import path

from .views import (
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
    path("tautan/", TautanTerkaitListView.as_view(), name="tautan-list"),
    path("pesan/", PesanMasukCreateView.as_view(), name="pesan-create"),
]