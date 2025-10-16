from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

class Command(BaseCommand):
    help = "Crea usuario admin/admin:secret si no existe."

    def handle(self, *args, **kwargs):
        User = get_user_model()
        if not User.objects.filter(username="admin").exists():
            User.objects.create_superuser(
                username="admin",
                password="secret",
                email="admin@example.com"
            )
            self.stdout.write(self.style.SUCCESS("Usuario admin creado (admin/secret)."))
        else:
            self.stdout.write("Usuario admin ya existe.")
