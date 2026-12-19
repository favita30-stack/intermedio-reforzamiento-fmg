from django.urls import path
from . import views

urlpatterns = [
    # Reforzamiento 02
    path('peliculas/por-duracion/', views.peliculas_por_duracion, name='peliculas_por_duracion'),
    path('cine/estadisticas/', views.cine_estadisticas, name='cine_estadisticas'),

    # Reforzamiento 03: películas
    path('peliculas/', views.PeliculaListView.as_view(), name='pelicula_list'),
    path('peliculas/crear/', views.PeliculaCreateView.as_view(), name='pelicula_create'),
    path('peliculas/<int:pk>/', views.PeliculaDetailView.as_view(), name='pelicula_detail'),
    path('peliculas/<int:pk>/editar/', views.PeliculaUpdateView.as_view(), name='pelicula_update'),
    path('peliculas/<int:pk>/eliminar/', views.PeliculaDeleteView.as_view(), name='pelicula_delete'),

    # Reforzamiento 03: funciones
    path('funciones/economicas/', views.FuncionesEconomicasView.as_view(), name='funciones_economicas'),
    path('funciones/premium/', views.FuncionesPremiumView.as_view(), name='funciones_premium'),
    path('funciones/no-disponibles/', views.FuncionesNoDisponiblesView.as_view(), name='funciones_no_disponibles'),
]