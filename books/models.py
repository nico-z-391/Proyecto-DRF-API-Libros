from django.db import models

class books(models.Model):
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    autor = models.CharField(max_length=200)
    fecha_agregado = models.DateTimeField(auto_now_add=True)

