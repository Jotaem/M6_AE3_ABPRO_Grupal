# mi_proyecto/urls.py
from django.contrib import admin
from django.urls import path, include
# Importaciones para servir archivos de medios en desarrollo
from django.conf import settings
from django.conf.urls.static import static
from recetas.views import RecetasListView

urlpatterns = [
    path('admin/', admin.site.urls),
    # La página de inicio ahora es la lista de recetas, usando el nombre 'home'
    path('', RecetasListView.as_view(), name='home'),
    # Cuando alguien vaya a /recetas/, usaremos las URLs de la app recetas
    path('recetas/', include('recetas.urls')),
]

# 2. AÑADE ESTA LÍNEA AL FINAL
# Esta línea le dice a Django: "En modo de desarrollo (DEBUG=True),
# sirve los archivos que están en la carpeta MEDIA_ROOT."
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)