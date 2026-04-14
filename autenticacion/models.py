from django.db import models
from django.contrib.auth.models import User

# Candidatos que se postulan
class Candidato(models.Model):
    nombre = models.CharField(max_length=100)
    partido = models.CharField(max_length=100)
    propuesta = models.TextField()

    def __str__(self):
        return self.nombre

# Registro de votos
class Voto(models.Model):
    voter = models.OneToOneField(User, on_delete=models.CASCADE) # Solo un voto por usuario
    candidato = models.ForeignKey(Candidato, on_delete=models.CASCADE)
    fecha_voto = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Voto de {self.voter.username} a {self.candidato.nombre}"
