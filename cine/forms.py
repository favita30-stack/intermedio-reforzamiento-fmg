from django import forms
from cartelera.models import Pelicula


class PeliculaForm(forms.ModelForm):
    class Meta:
        model = Pelicula
        fields = ['titulo', 'genero', 'duracion', 'clasificacion']
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control'}),
            'genero': forms.TextInput(attrs={'class': 'form-control'}),
            'duracion': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'clasificacion': forms.TextInput(attrs={'class': 'form-control'}),
        }