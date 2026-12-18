
from django.shortcuts import render
from .models import Pelicula


def lista_cartelera(request):
    peliculas = Pelicula.objects.all()
    return render(request, 'cartelera/cartelera.html', {'peliculas': peliculas})


# Create your views here.
