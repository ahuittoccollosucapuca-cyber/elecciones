from django.db import models

from django.db import models

class Pregunta(models.Model):
    texto = models.CharField(max_length=200)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.texto

class Opcion(models.Model):
    pregunta = models.ForeignKey(Pregunta, on_delete=models.CASCADE, related_name='opciones')
    candidato = models.CharField(max_length=100)
    imagen = models.ImageField(upload_to='candidatos/', blank=True, null=True)
    votos = models.IntegerField(default=0)

    def __str__(self):
        return self.candidato
