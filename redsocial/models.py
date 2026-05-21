from django.db import models

class Redsocial(models.Model):
    name = models.CharField(max_length=100, verbose_name="Red Social")
    link = models.URLField(verbose_name="Enlace/Link")

    class Meta:
        verbose_name = "Red Social"
        verbose_name_plural = "Redes Sociales"

    def __str__(self):
        return self.name
