from django.db.models import Avg, Min, Max, Sum, Count
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from cartelera.models import Pelicula
from programacion.models import Funcion
from ventas.models import Entrada, SnackCompra
from .forms import PeliculaForm

ESTADOS_ACTIVOS = ['Programada', 'En curso']


# ---------- Reforzamiento 02 (se mantienen) ----------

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


# ---------- Reforzamiento 03: CRUD de películas ----------

class PeliculaListView(ListView):
    model = Pelicula
    template_name = 'cine/pelicula_list.html'
    context_object_name = 'peliculas'

    def get_queryset(self):
        queryset = Pelicula.objects.order_by('titulo')
        q = self.request.GET.get('q', '').strip()
        if q:
            queryset = queryset.filter(titulo__icontains=q)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['q'] = self.request.GET.get('q', '').strip()
        context['total'] = self.object_list.count()
        return context


class PeliculaDetailView(DetailView):
    model = Pelicula
    template_name = 'cine/pelicula_detail.html'
    context_object_name = 'pelicula'


class PeliculaCreateView(CreateView):
    model = Pelicula
    form_class = PeliculaForm
    template_name = 'cine/pelicula_form.html'
    success_url = reverse_lazy('pelicula_list')


class PeliculaUpdateView(UpdateView):
    model = Pelicula
    form_class = PeliculaForm
    template_name = 'cine/pelicula_form.html'
    success_url = reverse_lazy('pelicula_list')


class PeliculaDeleteView(DeleteView):
    model = Pelicula
    template_name = 'cine/pelicula_confirm_delete.html'
    context_object_name = 'pelicula'
    success_url = reverse_lazy('pelicula_list')


# ---------- Reforzamiento 03: funciones con ListView ----------

class FuncionesBaseView(ListView):
    template_name = 'cine/funciones_list.html'
    context_object_name = 'funciones'
    titulo = ''

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = self.titulo
        context['total'] = self.object_list.count()
        return context


class FuncionesEconomicasView(FuncionesBaseView):
    titulo = 'Funciones económicas'

    def get_queryset(self):
        return (Funcion.objects.select_related('pelicula', 'sala')
                .filter(precio__lte=15, estado__in=ESTADOS_ACTIVOS)
                .order_by('precio'))


class FuncionesPremiumView(FuncionesBaseView):
    titulo = 'Funciones premium'

    def get_queryset(self):
        return (Funcion.objects.select_related('pelicula', 'sala')
                .filter(precio__gt=15, estado__in=ESTADOS_ACTIVOS)
                .order_by('-precio'))


class FuncionesNoDisponiblesView(FuncionesBaseView):
    titulo = 'Funciones no disponibles'

    def get_queryset(self):
        return (Funcion.objects.select_related('pelicula', 'sala')
                .exclude(estado__in=ESTADOS_ACTIVOS))