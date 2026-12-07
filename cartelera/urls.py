from django.urls import path
from . import views

urlpatterns = [
    path('cartelera/', views.lista_cartelera, name='cartelera'),
]