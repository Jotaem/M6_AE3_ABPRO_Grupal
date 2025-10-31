from django.urls import path
from . import views

urlpatterns = [
    # Apuntamos la ruta a la nueva vista 'home'
    path('', views.home, name='home'), 
]