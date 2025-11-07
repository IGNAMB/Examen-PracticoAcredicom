from django import forms
from .models import tarea, usuario
from django.contrib.auth.forms import UserCreationForm

class UsuarioForm(UserCreationForm):
    class Meta:
        model = usuario
        fields = ['username', 'nombre_completos', 'correo', 'rol', 'password1', 'password2', 'rol']

class TareaForm(forms.ModelForm):
    class Meta:
        model = tarea
        fields = ['nombre', 'fecha_vencimiento', 'prioridad', 'estado', 'usuario_asignado']