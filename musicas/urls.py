from django.urls import path

from . import views

urlpatterns = [
    path("", views.pagina, name="pagina_inicial"),
    path("api/musicas/", views.musicas, name="api_musicas"),
    path("api/musicas/<int:id>/", views.musica_detalhe, name="api_musica_detalhe"),
]
