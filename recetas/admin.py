from django.contrib import admin
from .models import Receta

# Registra el modelo Receta para que aparezca en el sitio de administración
admin.site.register(Receta)