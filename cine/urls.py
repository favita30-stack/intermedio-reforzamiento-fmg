from django.urls import path
from . import views

urlpatterns = [
    path('peliculas/por-duracion/', views.peliculas_por_duracion, name='peliculas_por_duracion'),
    path('cine/estadisticas/', views.cine_estadisticas, name='cine_estadisticas'),
    path('funciones/economicas/', views.funciones_economicas, name='funciones_economicas'),
    path('funciones/premium/', views.funciones_premium, name='funciones_premium'),
    path('funciones/no-disponibles/', views.funciones_no_disponibles, name='funciones_no_disponibles'),
]