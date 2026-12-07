from django.db import models


class Pelicula(models.Model):
    titulo = models.CharField(max_length=150)
    genero = models.CharField(max_length=50)
    duracion = models.PositiveIntegerField(help_text="Duración en minutos")
    clasificacion = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.titulo} ({self.clasificacion})"


from django.db import models

# Create your models here.
