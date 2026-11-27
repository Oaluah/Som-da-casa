from django.db import models


class Musica(models.Model):
    titulo = models.CharField(max_length=200)
    artista = models.CharField(max_length=120)
    album = models.CharField(max_length=160)
    ano = models.PositiveIntegerField()
    genero = models.CharField(max_length=80)
    favorita = models.BooleanField(default=False)

    class Meta:
        ordering = ["titulo"]
        verbose_name = "música"
        verbose_name_plural = "músicas"

    def __str__(self):
        return f"{self.titulo} — {self.artista}"
