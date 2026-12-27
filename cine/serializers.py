from rest_framework import serializers

from cartelera.models import Pelicula
from programacion.models import Funcion
from ventas.models import Entrada, SnackCompra


class PeliculaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pelicula
        fields = ['id', 'titulo', 'genero', 'duracion', 'clasificacion']


class FuncionSerializer(serializers.ModelSerializer):
    pelicula_titulo = serializers.CharField(source='pelicula.titulo', read_only=True)
    sala_nombre = serializers.CharField(source='sala.nombre', read_only=True)

    class Meta:
        model = Funcion
        fields = ['id', 'pelicula', 'pelicula_titulo', 'sala', 'sala_nombre',
                  'fecha_hora', 'precio', 'estado']


class EntradaSerializer(serializers.ModelSerializer):
    # 'funcion' recibe el ID al registrar; 'funcion_detalle' es solo lectura
    funcion_detalle = FuncionSerializer(source='funcion', read_only=True)

    class Meta:
        model = Entrada
        fields = ['id', 'funcion', 'funcion_detalle', 'asiento', 'vendido']


class SnackCompraSerializer(serializers.ModelSerializer):
    class Meta:
        model = SnackCompra
        fields = ['id', 'entrada', 'producto', 'cantidad', 'precio_unitario']


class PeliculaTopVendidasSerializer(serializers.ModelSerializer):
    total_entradas_vendidas = serializers.IntegerField(read_only=True)

    class Meta:
        model = Pelicula
        fields = ['titulo', 'genero', 'total_entradas_vendidas']