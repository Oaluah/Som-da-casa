from django.contrib import admin
from .models import Musica


@admin.register(Musica)
class MusicaAdmin(admin.ModelAdmin):
    list_display = ("titulo", "artista", "album", "ano", "genero", "favorita")
    list_filter = ("genero", "favorita", "ano")
    search_fields = ("titulo", "artista", "album")
