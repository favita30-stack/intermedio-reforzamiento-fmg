from django.shortcuts import render


def lista_cartelera(request):
    peliculas = [
        {'titulo': 'Dune: Parte Dos', 'genero': 'Ciencia Ficción', 'duracion': 166, 'clasificacion': 'PG-13'},
        {'titulo': 'Intensamente 2', 'genero': 'Animación', 'duracion': 96, 'clasificacion': 'ATP'},
        {'titulo': 'Oppenheimer', 'genero': 'Drama Histórico', 'duracion': 180, 'clasificacion': 'M14'},
        {'titulo': 'Wonka', 'genero': 'Fantasía / Musical', 'duracion': 116, 'clasificacion': 'ATP'},
        {'titulo': 'Avatar: El Camino del Agua', 'genero': 'Aventura', 'duracion': 192, 'clasificacion': 'PG-13'},
        {'titulo': 'Un Lugar en Silencio: Día Uno', 'genero': 'Suspenso', 'duracion': 99, 'clasificacion': 'M14'},
    ]
    # Para probar el escenario vacío, comenta la lista de arriba y deja: peliculas = []
    return render(request, 'cartelera/cartelera.html', {'peliculas': peliculas})


from django.shortcuts import render

# Create your views here.
