from django.db.models import Avg, Min, Max, Sum, Count
from django.shortcuts import render

from cartelera.models import Pelicula
from programacion.models import Funcion
from ventas.models import Entrada, SnackCompra

ESTADOS_ACTIVOS = ['Programada', 'En curso']


def peliculas_por_duracion(request):
    cortas = Pelicula.objects.filter(duracion__lt=90).order_by('duracion')
    medias = Pelicula.objects.filter(duracion__range=(90, 120)).order_by('duracion')
    largas = Pelicula.objects.filter(duracion__gt=120).order_by('duracion')
    return render(request, 'cine/peliculas_por_duracion.html', {
        'cortas': cortas, 'total_cortas': cortas.count(),
        'medias': medias, 'total_medias': medias.count(),
        'largas': largas, 'total_largas': largas.count(),
    })


def cine_estadisticas(request):
    peliculas = Pelicula.objects.aggregate(
        total=Count('id'), promedio=Avg('duracion'),
        minima=Min('duracion'), maxima=Max('duracion'),
    )
    funciones = Funcion.objects.aggregate(total=Count('id'), precio_promedio=Avg('precio'))
    total_entradas = Entrada.objects.count()
    total_snacks = SnackCompra.objects.aggregate(total=Sum('cantidad'))['total'] or 0
    return render(request, 'cine/cine_estadisticas.html', {
        'peliculas': peliculas,
        'funciones': funciones,
        'total_entradas': total_entradas,
        'total_snacks': total_snacks,
    })


def funciones_economicas(request):
    funciones = (Funcion.objects.select_related('pelicula', 'sala')
                 .filter(precio__lte=15, estado__in=ESTADOS_ACTIVOS)
                 .order_by('precio'))
    return render(request, 'cine/funciones_list.html', {
        'titulo': 'Funciones económicas', 'funciones': funciones, 'total': funciones.count(),
    })


def funciones_premium(request):
    funciones = (Funcion.objects.select_related('pelicula', 'sala')
                 .filter(precio__gt=15, estado__in=ESTADOS_ACTIVOS)
                 .order_by('-precio'))
    return render(request, 'cine/funciones_list.html', {
        'titulo': 'Funciones premium', 'funciones': funciones, 'total': funciones.count(),
    })


def funciones_no_disponibles(request):
    funciones = (Funcion.objects.select_related('pelicula', 'sala')
                 .exclude(estado__in=ESTADOS_ACTIVOS))
    return render(request, 'cine/funciones_list.html', {
        'titulo': 'Funciones no disponibles', 'funciones': funciones, 'total': funciones.count(),
    })