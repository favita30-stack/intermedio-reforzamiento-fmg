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

from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from . import views, api_views

urlpatterns = [
    # Reforzamiento 02
    path('peliculas/por-duracion/', views.peliculas_por_duracion, name='peliculas_por_duracion'),
    path('cine/estadisticas/', views.cine_estadisticas, name='cine_estadisticas'),

    # Reforzamiento 03
    path('peliculas/', views.PeliculaListView.as_view(), name='pelicula_list'),
    path('peliculas/crear/', views.PeliculaCreateView.as_view(), name='pelicula_create'),
    path('peliculas/<int:pk>/', views.PeliculaDetailView.as_view(), name='pelicula_detail'),
    path('peliculas/<int:pk>/editar/', views.PeliculaUpdateView.as_view(), name='pelicula_update'),
    path('peliculas/<int:pk>/eliminar/', views.PeliculaDeleteView.as_view(), name='pelicula_delete'),
    path('funciones/economicas/', views.FuncionesEconomicasView.as_view(), name='funciones_economicas'),
    path('funciones/premium/', views.FuncionesPremiumView.as_view(), name='funciones_premium'),
    path('funciones/no-disponibles/', views.FuncionesNoDisponiblesView.as_view(), name='funciones_no_disponibles'),

    # Reforzamiento 04: JWT
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Reforzamiento 04: APIs
    path('api/peliculas/', api_views.PeliculaListCreateAPIView.as_view(), name='api_pelicula_list'),
    path('api/peliculas/top-vendidas/', api_views.PeliculasTopVendidasAPIView.as_view(), name='api_peliculas_top_vendidas'),
    path('api/peliculas/<int:pk>/', api_views.PeliculaRetrieveUpdateDestroyAPIView.as_view(), name='api_pelicula_detail'),
    path('api/entradas/', api_views.EntradaListCreateAPIView.as_view(), name='api_entrada_list'),
    path('api/snacks/', api_views.SnackCompraListAPIView.as_view(), name='api_snack_list'),
]