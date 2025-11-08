from django import forms
from .models import tarea, usuario
from django.contrib.auth.forms import UserCreationForm

class UsuarioForm(UserCreationForm):
    class Meta:
        model = usuario
        fields = ['nombre_completos', 'correo', 'estado', 'rol']  


class TareaForm(forms.ModelForm):
    class Meta:
        model = tarea
        fields = ['nombre', 'fecha_vencimiento', 'estado', 'usuario_asignado']  
