from django.db import models

class organizacion(models.Model):
    nombre = models.CharField()
    tipo = models.CharField(max_length=100, choices=[('fundación', 'fundación'), ('Junta de Vecinos', 'Junta de Vecinos'), ('club deportivo', 'club deportivo')])
    dirección = models.CharField(max_length=100)
    contacto = models.CharField(max_length=100)
    descripcion = models.TextField()
   

    def __str__(self):
        return self.nombre