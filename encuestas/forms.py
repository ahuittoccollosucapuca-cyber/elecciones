from django import forms
from .models import Pregunta, Opcion

class PreguntaForm(forms.ModelForm):
    class Meta:
        model = Pregunta
        fields = ['texto']
        widgets = {
            'texto': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. ¿Por quién votarías?'})
        }

class OpcionForm(forms.ModelForm):
    class Meta:
        model = Opcion
        fields = ['pregunta', 'candidato', 'imagen']
        widgets = {
            'pregunta': forms.Select(attrs={'class': 'form-select'}),
            'candidato': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre del candidato'}),
            'imagen': forms.FileInput(attrs={'class': 'form-control'}),
        }