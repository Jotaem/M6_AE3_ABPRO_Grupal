# recetas/urls.py
from django.urls import path
from .views import RecetasListView, RecetaDetailView, contact_view, ContactSuccessView

urlpatterns = [
    # URL para la lista de recetas. ej: /recetas/
    path('', RecetasListView.as_view(), name='recetas-list'),
    # URL para el detalle de una receta. ej: /recetas/1/
    path('<int:pk>/', RecetaDetailView.as_view(), name='receta-detail'),
    # URL para la página de contacto
    path('contacto/', contact_view, name='contact'),
    # URL para la página de éxito del contacto
    path('contacto/enviado/', ContactSuccessView.as_view(), name='contact-success'),
]