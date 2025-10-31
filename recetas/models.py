from django.db import models

class Receta(models.Model):
    nombre = models.CharField(max_length=200)
    ingredientes = models.TextField()
    instrucciones = models.TextField()
    # 'uploads/' será la carpeta dentro de 'media' donde se guardarán las imágenes
    imagen = models.ImageField(upload_to='')

    def __str__(self):
        return self.nombre
