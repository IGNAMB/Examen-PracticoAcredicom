from django.apps import AppConfig


class TareasConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'tareas'

    def ready(self):
        from django.contrib.auth import get_user_model
        Usuario = get_user_model()
        if not Usuario.objects.filter(username='admin').exists():
            Usuario.objects.create_user(username='admin', password='12345')
