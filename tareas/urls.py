from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('admin/', views.dashboard_admin, name='dashboard_admin'),
    path('usuario/', views.dashboard_usuario, name='dashboard_usuario'),
    path('crear_tarea/', views.create_tarea, name='create_tarea'),
    path('editar_tarea/<int:id>/', views.editar_tarea, name='editar_tarea'),
    path('eliminar_tarea/<int:id>/', views.eliminar_tarea, name='eliminar_tarea'),
    path('logout/', views.logout_view, name='logout'),
]