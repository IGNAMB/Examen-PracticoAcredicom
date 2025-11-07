from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import tarea
from .forms import TareaForm


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            if hasattr(user, 'rol') and user.rol == 'ADMIN':
                return redirect('dashboard_admin')
            else:
                return redirect('dashboard_usuario')
        else:
            return render(request, 'tareas/login.html', {'error': 'Credenciales incorrectas'})

    return render(request, 'tareas/login.html')


@login_required
def dashboard_admin(request):
    tareas = tarea.objects.all()
    return render(request, 'tareas/dashboard_admin.html', {'tareas': tareas})



@login_required
def dashboard_usuario(request):
    tareas = tarea.objects.filter(usuario_asignado=request.user)
    return render(request, 'tareas/dashboard_usuario.html', {'tareas': tareas})



@login_required
def create_tarea(request):
    if request.method == 'POST':
        form = TareaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard_admin')
    else:
        form = TareaForm()
    return render(request, 'tareas/form_tarea.html', {'form': form})



@login_required
def editar_tarea(request, id):
    tarea_obj = get_object_or_404(tarea, id=id)
    form = TareaForm(request.POST or None, instance=tarea_obj)
    if form.is_valid():
        form.save()
        return redirect('dashboard_admin')
    return render(request, 'tareas/form_tarea.html', {'form': form})


@login_required
def eliminar_tarea(request, id):
    tarea_obj = get_object_or_404(tarea, id=id)
    tarea_obj.delete()
    return redirect('dashboard_admin')



def logout_view(request):
    logout(request)
    return redirect('login')
