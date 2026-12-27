from django.db.models import Count
from rest_framework.generics import (
    ListCreateAPIView, RetrieveUpdateDestroyAPIView, ListAPIView,
)
from rest_framework.permissions import IsAuthenticated

from cartelera.models import Pelicula
from ventas.models import Entrada, SnackCompra
from .serializers import (
    PeliculaSerializer, EntradaSerializer, SnackCompraSerializer,
    PeliculaTopVendidasSerializer,
)


class PeliculaListCreateAPIView(ListCreateAPIView):
    serializer_class = PeliculaSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Pelicula.objects.order_by('id')
        search = self.request.query_params.get('search', '').strip()
        if search:
            queryset = queryset.filter(titulo__icontains=search)
        return queryset


class PeliculaRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Pelicula.objects.all()
    serializer_class = PeliculaSerializer
    permission_classes = [IsAuthenticated]


class EntradaListCreateAPIView(ListCreateAPIView):
    queryset = Entrada.objects.select_related('funcion__pelicula', 'funcion__sala').order_by('id')
    serializer_class = EntradaSerializer
    permission_classes = [IsAuthenticated]


class SnackCompraListAPIView(ListAPIView):
    serializer_class = SnackCompraSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = SnackCompra.objects.select_related('entrada').order_by('id')
        search = self.request.query_params.get('search', '').strip()
        if search:
            queryset = queryset.filter(producto__icontains=search)
        return queryset


class PeliculasTopVendidasAPIView(ListAPIView):
    serializer_class = PeliculaTopVendidasSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return (Pelicula.objects
                .filter(funcion__entrada__vendido=True)
                .annotate(total_entradas_vendidas=Count('funcion__entrada'))
                .order_by('-total_entradas_vendidas'))