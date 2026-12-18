from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect          # NUEVA

urlpatterns = [
    path('admin/', admin.site.urls),
    path('cartelera/', include('cartelera.urls')),   # déjala como ya la tienes
    path('', lambda request: redirect('cartelera')), # NUEVA
    path('', include('cine.urls')),
]
